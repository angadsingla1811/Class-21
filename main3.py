#Matching words
def matchwords (words):
    ctr = 0
    lst = []
    for i in words:
        if len(i)>1 and i[0]==i[-1]:
            ctr+=1
            lst.append(i)
    print("Matching words are", lst)
    return ctr
sample=matchwords(["jalaj", "race car", "wow", "Angad", "mom", "dad", "YAYAYAY" ])
print("Number of matching words found are", sample)