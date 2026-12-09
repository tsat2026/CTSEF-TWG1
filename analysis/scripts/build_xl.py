# --- RECOVERY PATCH (2026-12-08): the only change from the 6 Dec original is that the
# --- hardcoded cloud paths are now flags. Run from the project root (the folder holding DATA\), or pass the flags.
import argparse as _ap, os as _os
_p=_ap.ArgumentParser()
_p.add_argument("--results",default=_os.path.join("DATA","seq2func_crispri_eval","results"),help="seq2func_crispri_eval/results folder")
_p.add_argument("--bench",default=_os.path.join("DATA","CRISPR_comparison","resources","crispr_data"),help="CRISPR_comparison/resources/crispr_data folder")
_p.add_argument("--out",default="22-CRISPRi-predictions-explained-V1.xlsx",help="build_xl.py output workbook path")
_a=_p.parse_args()
_RESULTS=_os.path.join(_a.results,""); _BENCH=_os.path.join(_a.bench,"")
# --- end patch
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

R=_RESULTS
SRC={
 "Fulco":{"Borzoi":"test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv",
          "AlphaGenome":"test_Fulco_alphagenome/Fulco_AlphaGenome_base_rna_seq_results.csv",
          "AlphaGenome2":"test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv"},
 "Gasperini":{"Borzoi":"test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv",
          "AlphaGenome":"test_Gasperini_alphagenome/Gasperini_AlphaGenome_base_rna_seq_results.csv",
          "AlphaGenome2":"test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv"},
}
K=["gene_id","enh_loc"]
def build(screen):
    m=SRC[screen]; base=pd.read_csv(R+m["Borzoi"])[K+["gene_name","enh_dist","y_delta","pred_delta"]]
    base=base.rename(columns={"pred_delta":"Borzoi"})
    for mod in ["AlphaGenome","AlphaGenome2"]:
        d=pd.read_csv(R+m[mod])[K+["pred_delta"]].rename(columns={"pred_delta":mod})
        base=base.merge(d,on=K,how="left")
    return base.sort_values("enh_dist").reset_index(drop=True)

AR="Arial"
H=Font(name=AR,bold=True,color="FFFFFF",size=10); HF=PatternFill("solid",fgColor="1F3864")
B=Font(name=AR,size=10); BB=Font(name=AR,bold=True,size=10)
T=Font(name=AR,bold=True,size=14); S=Font(name=AR,size=9,italic=True,color="595959")
thin=Border(bottom=Side(style="thin",color="BFBFBF"))
YF=PatternFill("solid",fgColor="FFF2CC")
wb=Workbook(); wb.remove(wb.active)

# ---------- ReadMeFirst ----------
ws=wb.create_sheet("ReadMeFirst"); ws.column_dimensions["A"].width=112
rows=[("T","What this workbook is"),
("S","Built 2026-12-06 from github.com/Al-Murphy/seq2func_crispri_eval, commit 3628b604. No model was run: these are the authors' own published predictions."),
("","",),
("B","ONE ROW = ONE ENHANCER-GENE PAIR."),
("P","An enhancer is a stretch of DNA that acts as a volume knob for a gene. It can sit far away from the gene it controls. A 'pair' is one enhancer joined to one gene it was tested against."),
("","",),
("B","THE TWO NUMBERS THAT MATTER"),
("P","y_delta  = what the EXPERIMENT measured. Scientists switched the enhancer off with CRISPR interference and measured how far the gene's output fell. 0.30 means the gene dropped 30%."),
("P","pred_*   = what the AI MODEL predicted for the same pair, on the same scale. Computed as (wild type - enhancer removed) / wild type."),
("P","Because both are on the same scale, you can divide one by the other. That ratio is the whole project."),
("","",),
("B","THE RATIO, AND WHY IT IS THE POINT"),
("P","ratio = predicted / measured.   1.00 = perfect.   0.25 = the model predicted only a quarter of the real effect."),
("P","shortfall = 1 / ratio. A ratio of 0.25 means the model is 4x too small."),
("P","The published failure is that the ratio FALLS AS DISTANCE GROWS. Far enhancers are underestimated worst. See the DistanceBins sheet."),
("","",),
("B","WHY A RATIO IS SOMETIMES BLANK"),
("P","A ratio only makes sense when both numbers point the same way and neither is zero. Some predictions have the WRONG SIGN: the experiment measured a drop, the model predicted a rise."),
("P","Those rows get usable = 0 and a blank ratio. They are not errors, they are a finding: 17 of 63 Fulco pairs fail this way with Borzoi. A multiplicative correction cannot fix a sign error."),
("","",),
("B","WHAT EACH SHEET HOLDS"),
("P","Gasperini    417 pairs, the larger screen. Distances 1 kb to 261 kb. This is the workhorse."),
("P","Fulco         63 pairs, the smaller screen. Distances 1.3 kb to 106 kb. Too small to fit a curve on alone."),
("P","DistanceBins  the core result: average ratio per distance band, per model. Live formulas."),
("P","ModelCompare  how well each of six models correlates with measurement, as published by the authors."),
("P","Provenance    exact files, commit hash, and what is computed here versus copied."),
("","",),
("B","HOW TO READ DistanceBins IN ONE SENTENCE"),
("P","If the 'mean ratio' column falls as you read down the distance bands, the error has a pattern, which is hypothesis H1 - and a pattern is something you can correct."),
]
r=1
for kind,txt in rows:
    c=ws.cell(row=r,column=1,value=txt if txt else None)
    c.font={"T":T,"S":S,"B":BB,"P":B,"":B}[kind]
    c.alignment=Alignment(wrap_text=True,vertical="top")
    if kind=="P": ws.row_dimensions[r].height=28
    r+=1

# ---------- data sheets ----------
HDR=["gene_name","enh_loc","enh_dist_bp","distance_kb","y_delta_measured",
     "pred_Borzoi","pred_AlphaGenome","pred_AlphaGenome2",
     "ratio_Borzoi","ratio_AlphaGenome","ratio_AlphaGenome2",
     "usable_Borzoi","usable_AlphaGenome","usable_AlphaGenome2","log10_distance"]
NTOT={}
for screen in ["Gasperini","Fulco"]:
    df=build(screen); NTOT[screen]=len(df)
    ws=wb.create_sheet(screen)
    for j,h in enumerate(HDR,1):
        c=ws.cell(row=1,column=j,value=h); c.font=H; c.fill=HF
        c.alignment=Alignment(wrap_text=True,vertical="center")
    ws.freeze_panes="A2"
    for i,row in df.iterrows():
        r=i+2
        ws.cell(row=r,column=1,value=row.gene_name).font=B
        ws.cell(row=r,column=2,value=row.enh_loc).font=B
        ws.cell(row=r,column=3,value=float(row.enh_dist)).font=B
        ws.cell(row=r,column=4,value=f"=C{r}/1000").font=B
        ws.cell(row=r,column=5,value=float(row.y_delta)).font=B
        for k,mod in enumerate(["Borzoi","AlphaGenome","AlphaGenome2"]):
            v=row[mod]
            ws.cell(row=r,column=6+k,value=None if pd.isna(v) else float(v)).font=B
        for k in range(3):
            pc=get_column_letter(6+k)
            ws.cell(row=r,column=9+k,value=f'=IF(AND($E{r}>0,{pc}{r}>0),{pc}{r}/$E{r},"")').font=B
            ws.cell(row=r,column=12+k,value=f'=IF(AND($E{r}>0,{pc}{r}>0),1,0)').font=B
        ws.cell(row=r,column=15,value=f"=LOG10(C{r})").font=B
        for j in range(1,16): ws.cell(row=r,column=j).border=thin
    for j,w in enumerate([13,26,12,11,15,13,15,16,12,15,16,12,14,15,12],1):
        ws.column_dimensions[get_column_letter(j)].width=w
    last=len(df)+1
    for col in [4,15]:
        for r in range(2,last+1): ws.cell(row=r,column=col).number_format="0.00"
    for col in [5,6,7,8]:
        for r in range(2,last+1): ws.cell(row=r,column=col).number_format="0.0000"
    for col in [9,10,11]:
        for r in range(2,last+1): ws.cell(row=r,column=col).number_format="0.000"
    ws.cell(row=last+2,column=1,value="Columns C, E, F, G, H are copied verbatim from the source CSVs. Every other column is a live formula.").font=S

# ---------- DistanceBins ----------
ws=wb.create_sheet("DistanceBins"); ws.column_dimensions["A"].width=22
for j,w in zip(range(2,12),[10,10,9,13,13,9,13,13,9]): ws.column_dimensions[get_column_letter(j)].width=w
BINS=[("under 10 kb",0,10000),("10 to 30 kb",10000,30000),("30 to 70 kb",30000,70000),("over 70 kb",70000,10**9)]
r=1
ws.cell(row=r,column=1,value="Does the shortfall get worse with distance?").font=T; r+=1
ws.cell(row=r,column=1,value="Mean ratio = average of predicted/measured for usable pairs in that band. If it falls down a column, H1 holds. Live formulas over the data sheets.").font=S
ws.cell(row=r,column=1).alignment=Alignment(wrap_text=True); ws.row_dimensions[r].height=26; r+=2
for screen in ["Gasperini","Fulco"]:
    ws.cell(row=r,column=1,value=f"{screen}  (n={NTOT[screen]} pairs)").font=BB; r+=1
    hdr=["distance band","from bp","to bp"]
    for mod in ["Borzoi","AlphaGenome","AlphaGenome2"]: hdr+= [f"n {mod}",f"mean ratio {mod}",f"shortfall {mod}"]
    for j,h in enumerate(hdr,1):
        c=ws.cell(row=r,column=j,value=h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="center")
    r+=1; first=r
    for lbl,lo,hi in BINS:
        ws.cell(row=r,column=1,value=lbl).font=B
        ws.cell(row=r,column=2,value=lo).font=B
        ws.cell(row=r,column=3,value=hi).font=B
        for k in range(3):
            rc=get_column_letter(9+k); uc=get_column_letter(12+k); base=4+k*3
            ws.cell(row=r,column=base,value=f'=COUNTIFS({screen}!$C:$C,">="&$B{r},{screen}!$C:$C,"<"&$C{r},{screen}!${uc}:${uc},1)').font=B
            ws.cell(row=r,column=base+1,value=f'=IF({get_column_letter(base)}{r}=0,"",AVERAGEIFS({screen}!${rc}:${rc},{screen}!$C:$C,">="&$B{r},{screen}!$C:$C,"<"&$C{r},{screen}!${uc}:${uc},1))').font=B
            ws.cell(row=r,column=base+1).number_format="0.000"
            ws.cell(row=r,column=base+2,value=f'=IF({get_column_letter(base+1)}{r}="","",1/{get_column_letter(base+1)}{r})').font=B
            ws.cell(row=r,column=base+2).number_format='0.0"x"'
            ws.cell(row=r,column=base+1).fill=YF
        for j in range(1,13): ws.cell(row=r,column=j).border=thin
        r+=1
    ws.cell(row=r,column=1,value="nearest band / farthest band").font=BB
    for k in range(3):
        base=4+k*3; cl=get_column_letter(base+1)
        ws.cell(row=r,column=base+1,value=f'=IF(OR({cl}{first}="",{cl}{first+3}=""),"",{cl}{first}/{cl}{first+3})').font=BB
        ws.cell(row=r,column=base+1).number_format='0.00"x worse"'
    r+=3

# ---------- ModelCompare ----------
ws=wb.create_sheet("ModelCompare"); ws.column_dimensions["A"].width=36
for j,w in zip(range(2,7),[8,13,13,15,15]): ws.column_dimensions[get_column_letter(j)].width=w
r=1; ws.cell(row=r,column=1,value="How well does each model correlate with measurement?").font=T; r+=1
ws.cell(row=r,column=1,value="Copied verbatim from the repo's own correlation_summary.csv files. Correlation measures ORDER, not SIZE: a model can score well here while every magnitude is several times too small. That gap is the project.").font=S
ws.cell(row=r,column=1).alignment=Alignment(wrap_text=True); ws.row_dimensions[r].height=30; r+=2
for screen,path in [("Fulco",R+"test_Fulco_borzoi/fulco_correlation_summary.csv"),("Gasperini",R+"test_Gasperini_borzoi/gasperini_correlation_summary.csv")]:
    d=pd.read_csv(path)
    ws.cell(row=r,column=1,value=screen).font=BB; r+=1
    for j,h in enumerate(["model / variant","n","Pearson r","Spearman rho","log2 Pearson r","log2 Spearman"],1):
        c=ws.cell(row=r,column=j,value=h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="center")
    r+=1
    for _,x in d.iterrows():
        ws.cell(row=r,column=1,value=str(x.label)).font=B
        ws.cell(row=r,column=2,value=int(x.n)).font=B
        for j,col in zip([3,4,5,6],["pearson_r","spearman_r","log2_pearson_r","log2_spearman_r"]):
            v=x[col]; cc=ws.cell(row=r,column=j,value=None if pd.isna(v) else float(v)); cc.font=B; cc.number_format="0.000"
        for j in range(1,7): ws.cell(row=r,column=j).border=thin
        r+=1
    r+=2

# ---------- Provenance ----------
ws=wb.create_sheet("Provenance"); ws.column_dimensions["A"].width=34; ws.column_dimensions["B"].width=78
r=1; ws.cell(row=r,column=1,value="Provenance").font=T; r+=2
prov=[("Repository","https://github.com/Al-Murphy/seq2func_crispri_eval"),
("Commit","3628b6044da053e4109e603be14f6086c4c823a1"),
("Commit date","Fri 13 Nov 2026 08:44:54 -0500, Alan Murphy"),
("Workbook built","2026-12-06"),
("Models run here","NONE. Every prediction is the authors' published output."),
("Fulco source files","results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv; results/test_Fulco_alphagenome/Fulco_AlphaGenome_base_rna_seq_results.csv; results/test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv"),
("Gasperini source files","results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv; results/test_Gasperini_alphagenome/Gasperini_AlphaGenome_base_rna_seq_results.csv; results/test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv"),
("Join key","gene_id + enh_loc, verified unique in both screens (0 duplicates)"),
("Copied verbatim","enh_dist_bp, y_delta_measured, pred_Borzoi, pred_AlphaGenome, pred_AlphaGenome2, and the whole ModelCompare sheet"),
("Computed by formula here","distance_kb, ratio_*, usable_*, log10_distance, and every cell on DistanceBins"),
("Effect-size units","pred_delta = (pred_wt - pred_crispri_mean) / (pred_wt + 1e-8); README line 367. y_delta is on the same fractional scale."),
("Genome build","GRCh38 / hg38. Gasperini pairs were lifted from hg19 by the source repo."),
("Known caveat","AlphaGenome 2 is served by a hosted API that is not version-pinned, so its numbers may shift if re-run. Borzoi and AlphaGenome 1 use fixed weights and reproduce exactly."),
("Known caveat","Mean is used on DistanceBins, not median, so the arithmetic stays visible as a formula. Medians are more robust and are reported in 21-H1-reproduction-V1.md."),
("Not included","HCR-FlowFISH (Reilly 2021, ENCSR455UGU), the registered held-out set. No model predictions exist for it anywhere; they must be computed."),
]
for k,v in prov:
    ws.cell(row=r,column=1,value=k).font=BB
    c=ws.cell(row=r,column=2,value=v); c.font=B; c.alignment=Alignment(wrap_text=True,vertical="top")
    ws.row_dimensions[r].height=30 if len(v)>90 else 15
    r+=1
wb.save(_a.out)
print("saved")
