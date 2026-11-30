
dna_sequence = "ATGCGTACGTTAGC"

print(dna_sequence)

print("Lenght of DNA sequence:", len(dna_sequence))

print("Number of A:", dna_sequence.count("A"))

print("Number of G:", dna_sequence.count("G"))

print("Number of T:", dna_sequence.count("T"))

print("Number of C:", dna_sequence.count("C"))

a_percentage = (dna_sequence.count("A") / len(dna_sequence)) * 100

print ("A percentage:", a_percentage)

t_percentage = (dna_sequence.count ("T") / len(dna_sequence)) * 100

print("T percentage:", t_percentage)

gc_percentage = ((dna_sequence.count("G") + dna_sequence.count("C")) / len(dna_sequence)) * 100

print( "GC percentage:", gc_percentage)

gc_percentage = 55
if gc_percentage > 70:
	print ("High GC content")
elif gc_percentage > 50:
	print ("Moderate GC content")
else:
	print ("GC content is 50% or lower")


dna_sequence = "ATGC"

print ("A")
print ("T")
print ("G")
print ("C")


dna_sequence = "ATGC"

for base in dna_sequence:
        print (base)

dna_sequence = "ATGCGTACGTTAGC"
for base in "ATGC":
	count = dna_sequence.count (base)
	print (base, ":", count)

