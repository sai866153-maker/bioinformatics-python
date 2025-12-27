def analyze_seq(seq):
  length = len(seq)
  gc = (seq.count("G")+seq.count("C"))/len(seq)*100
  return length,gc
def check_count(seq):
  seq.count("A") 
  seq.count("T") 
  seq.count("G") 
  seq.count("C")
  return seq.count("A"),seq.count("T"),seq.count("G"),seq.count("C")
#example
dna = "ATGCGCTATATATAGCTTATA"
l,g = analyze_seq(dna)
print("length:",l)
print("Gc composition",g)
a,t,g,c = check_count(dna)
print("no.of A",a)
print("no.of T",t)
print("no.of G",g)
print("no.of C",c)



                                 
