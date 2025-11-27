from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='P', unit='mm', format = 'A4')
df = pd.read_csv('topics.csv')
for index,row in df.iterrows():

   pdf.add_page()
   # set header
   pdf.set_font('Times', 'B', size=24)
   pdf.set_text_color(254,0,0)
   pdf.cell(w=0, h=12, text=row['Topic'], align="L", border=0)
   for y in range(20,298,10):
       pdf.line(10,y,200,y)
   pdf.line(10,20,200,20)


   pdf.set_text_color(254,0,0)
   pdf.line(10,21,200,21)
   # set the footer
   pdf.ln(257)
   pdf.set_font('Times', 'I', size=8)
   pdf.set_text_color(180,180,180)
   pdf.cell(w=0, h=10, text=row['Topic'], align="R")

   for i in range(row['Pages']-1):
       pdf.add_page()
       # set footer
       pdf.ln(257)
       pdf.set_font('Times', 'B', size=8)
       pdf.set_text_color(180,180,180)
       pdf.cell(w=0, h=10, text=row['Topic'], align="R")

       for y in range(20, 298, 10):
           pdf.line(10, y, 200, y)




pdf.output('output.pdf')