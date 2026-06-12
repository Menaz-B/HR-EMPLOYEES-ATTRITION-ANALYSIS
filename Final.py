import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import pandas as pd
import os

BG, ACCENT, WHITE = "#F4F6F9", "#F28C28", "#FFFFFF"
FONT = ("Segoe UI", 10)

STR_COLS = ["Work Life Balance","Performance Rating","Job Satisfaction","Designation",
            "Experience","Gender","Marital Status","Over18","Department",
            "Education Field","Education","Business Travel"]
INT_COLS = ["Emp ID","Previous Employer","Total  Working Years","Employee Count",
            "Monthly Income","Standard Hours","Training session","Tenure",
            "Overtime Per Month","Commute Distance","Year"]
LOGICAL_COLS = ["Attrition"]

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("HR Data Cleaner"); self.configure(bg=BG); self.resizable(False,False)
        self.file_path = tk.StringVar()
        self.dfs, self.cleaned, self.save_paths = {}, {}, []
        self._build_ui()

    def _lbl(self, p, t, **kw): return tk.Label(p, text=t, bg=BG, font=FONT, **kw)
    def _btn(self, p, t, cmd, w=22): return tk.Button(p, text=t, command=cmd, bg=ACCENT, fg=WHITE,
        font=("Segoe UI",10,"bold"), relief="flat", padx=8, pady=4, width=w, cursor="hand2")

    def _build_ui(self):
        hdr = tk.Frame(self, bg=ACCENT, pady=10)
        hdr.pack(fill="x")
        tk.Label(hdr, text="HR Data Cleaner", bg=ACCENT, fg=WHITE,
                 font=("Segoe UI",15,"bold")).pack()

        main = tk.Frame(self, bg=BG, padx=18, pady=12); main.pack(fill="both")

        # File section
        fs = tk.LabelFrame(main, text=" Input File ", bg=BG, font=FONT, fg=ACCENT); fs.pack(fill="x", pady=4)
        fr = tk.Frame(fs, bg=BG); fr.pack(fill="x", padx=8, pady=6)
        tk.Entry(fr, textvariable=self.file_path, width=46, font=FONT).pack(side="left", padx=(0,6))
        self._btn(fr, "Browse", self._browse, 10).pack(side="left")

        # Cleaning info
        info = tk.LabelFrame(main, text=" Cleaning Operations ", bg=BG, font=FONT, fg=ACCENT); info.pack(fill="x", pady=4)
        ops = ["(i) Drop blank rows","(ii) Drop duplicate rows","(iii) Remove constant columns",
               "(iv) Validate Attrition (Yes/No only)","(v) Validate string columns (drop numeric/logical values)",
               "(vi) Validate integer columns (drop non-integer values)","★ Sync both sheets by Emp ID"]
        for o in ops:
            tk.Label(info, text=o, bg=BG, font=("Segoe UI",9), anchor="w").pack(fill="x", padx=12, pady=1)

        self._btn(main, "✔  VALIDATE & CLEAN", self._clean, 30).pack(pady=8)

        # Log
        lg = tk.LabelFrame(main, text=" Summary Log ", bg=BG, font=FONT, fg=ACCENT); lg.pack(fill="both", pady=4)
        self.log = scrolledtext.ScrolledText(lg, height=10, width=68, font=("Courier",8),
                                              bg="#FAFAFA", state="disabled"); self.log.pack(padx=6, pady=6)

        # Bottom buttons
        bf = tk.Frame(main, bg=BG); bf.pack(pady=6)
        self._btn(bf, "💾 Save Cleaned CSVs", self._save, 22).pack(side="left", padx=4)
        self._btn(bf, "🐘 Connect to PostgreSQL", self._pg_dialog, 24).pack(side="left", padx=4)
        self._btn(bf, "✖ Close", self.destroy, 10).pack(side="left", padx=4)

    def _browse(self):
        p = filedialog.askopenfilename(filetypes=[("Excel","*.xlsx")])
        if p: self.file_path.set(p)

    def _log(self, msg):
        self.log.configure(state="normal")
        self.log.insert("end", msg+"\n"); self.log.see("end")
        self.log.configure(state="disabled")

    def _clean(self):
        path = self.file_path.get()
        if not path or not os.path.exists(path):
            messagebox.showerror("Error","Please select a valid .xlsx file."); return
        self.log.configure(state="normal"); self.log.delete("1.0","end"); self.log.configure(state="disabled")
        try:
            xl = pd.read_excel(path, sheet_name=None)
        except Exception as e:
            messagebox.showerror("Error", str(e)); return

        sheets = list(xl.keys())
        self._log(f"Loaded sheets: {sheets}\n{'='*55}")
        dfs = {s: xl[s].copy() for s in sheets}
        counts = {s: {"blank":0,"dup":0,"const":0,"logical":0,"str_val":0,"int_val":0} for s in sheets}

        # --- Per-sheet cleaning (cols that exist) ---
        for s, df in dfs.items():
            self._log(f"\n[Sheet: {s}]  Original rows: {len(df)}")
            # (i) blank rows
            before=len(df); df.dropna(how="all",inplace=True); counts[s]["blank"]=before-len(df)
            # (ii) duplicates
            before=len(df); df.drop_duplicates(inplace=True); counts[s]["dup"]=before-len(df)
            # (iii) constant columns
            const_cols=[c for c in df.columns if df[c].nunique(dropna=False)<=1]
            df.drop(columns=const_cols,inplace=True,errors="ignore"); counts[s]["const"]=len(const_cols)
            if const_cols: self._log(f"  Removed constant cols: {const_cols}")
            dfs[s] = df

        # --- Cross-sheet sync via Emp ID ---
        bad_ids = set()
        for s, df in dfs.items():
            if "Emp ID" not in df.columns: continue
            # (iv) Attrition
            if "Attrition" in df.columns:
                mask = ~df["Attrition"].isin(["Yes","No"])
                bad_ids |= set(df.loc[mask,"Emp ID"].dropna())
                counts[s]["logical"] += mask.sum()
            # (v) string cols
            for col in [c for c in STR_COLS if c in df.columns]:
                mask = df[col].apply(lambda x: isinstance(x,(int,float,bool)) if pd.notna(x) else False)
                bad_ids |= set(df.loc[mask,"Emp ID"].dropna())
                counts[s]["str_val"] += mask.sum()
            # (vi) int cols (skip Emp ID itself from dropping — we need it as key)
            for col in [c for c in INT_COLS if c in df.columns and c!="Emp ID"]:
                def not_int(x):
                    if pd.isna(x): return False
                    try: return int(x)!=x
                    except: return True
                mask = df[col].apply(not_int)
                bad_ids |= set(df.loc[mask,"Emp ID"].dropna())
                counts[s]["int_val"] += mask.sum()

        if bad_ids:
            self._log(f"\n  Dropping Emp IDs from ALL sheets: {sorted(bad_ids)}")
        for s, df in dfs.items():
            if "Emp ID" in df.columns:
                dfs[s] = df[~df["Emp ID"].isin(bad_ids)].reset_index(drop=True)
            else:
                dfs[s] = df.reset_index(drop=True)

        self.cleaned = dfs
        self._log(f"\n{'='*55}\nSUMMARY")
        total_rows = None
        for s in sheets:
            c=counts[s]; n=len(dfs[s])
            if total_rows is None: total_rows=n
            self._log(f"[{s}] Final rows: {n} | Blank:{c['blank']} Dup:{c['dup']} "
                      f"Const cols:{c['const']} Attrition:{c['logical']} "
                      f"StrVal:{c['str_val']} IntVal:{c['int_val']}")
        if len(sheets)==2 and len(dfs[sheets[0]])==len(dfs[sheets[1]]):
            self._log("✔ Both sheets have equal record counts.")
        self._log("\nReady to save. Click 'Save Cleaned CSVs'.")

    def _save(self):
        if not self.cleaned:
            messagebox.showwarning("No Data","Run VALIDATE & CLEAN first."); return
        for s, df in self.cleaned.items():
            p = filedialog.asksaveasfilename(title=f"Save '{s}'", defaultextension=".csv",
                                              initialfile=f"{s}_cleaned.csv",
                                              filetypes=[("CSV","*.csv")])
            if p:
                df.to_csv(p, index=False)
                self._log(f"Saved: {p}")

    def _pg_dialog(self):
        if not self.cleaned:
            messagebox.showwarning("No Data","Run VALIDATE & CLEAN first."); return
        win = tk.Toplevel(self); win.title("PostgreSQL Upload"); win.configure(bg=BG)
        fields = ["Host","Port","Database","Username","Password","Table Name"]
        defaults = ["localhost","5432","hrdb","postgres","","hr_data"]
        entries = {}
        tk.Label(win, text="PostgreSQL Connection", bg=ACCENT, fg=WHITE,
                 font=("Segoe UI",12,"bold"), pady=8).pack(fill="x")
        fg = tk.Frame(win, bg=BG, padx=18, pady=10); fg.pack()
        for i,(f,d) in enumerate(zip(fields,defaults)):
            tk.Label(fg, text=f+":", bg=BG, font=FONT, anchor="e", width=13).grid(row=i,column=0,pady=4,sticky="e")
            e = tk.Entry(fg, font=FONT, width=28, show="*" if f=="Password" else "")
            e.insert(0,d); e.grid(row=i,column=1,pady=4,padx=6)
            entries[f] = e
        status = tk.Label(win, text="", bg=BG, font=("Segoe UI",9)); status.pack()
        def get_engine():
            try:
                from sqlalchemy import create_engine
                h=entries["Host"].get(); port=entries["Port"].get()
                db=entries["Database"].get(); u=entries["Username"].get()
                pw=entries["Password"].get()
                return create_engine(f"postgresql+psycopg2://{u}:{pw}@{h}:{port}/{db}")
            except Exception as e:
                messagebox.showerror("Error",str(e)); return None
        def test():
            eng=get_engine()
            if eng:
                try: eng.connect(); status.config(text="✔ Connection successful!", fg="green")
                except Exception as e: status.config(text=f"✖ {e}", fg="red")
        def upload():
            eng=get_engine()
            if not eng: return
            tbl=entries["Table Name"].get()
            try:
                for i,(s,df) in enumerate(self.cleaned.items()):
                    df.to_sql(f"{tbl}_sheet{i+1}", eng, if_exists="replace", index=False)
                status.config(text="✔ Uploaded successfully!", fg="green")
            except Exception as e: status.config(text=f"✖ {e}", fg="red")
        bf = tk.Frame(win, bg=BG, pady=8); bf.pack()
        self._btn(bf,"Test Connection",test,18).pack(side="left",padx=4)
        self._btn(bf,"Upload to PostgreSQL",upload,20).pack(side="left",padx=4)
        self._btn(bf,"Close",win.destroy,10).pack(side="left",padx=4)

if __name__ == "__main__":
    App().mainloop()