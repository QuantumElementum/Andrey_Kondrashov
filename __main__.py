import os
import sys
import random
from pip.__2_parking_lot__ import matrica_mashin2
from itertools import count
from tokenize import group


def main():
    print("MAIN")
    #The first thing to do is take the user’s size
    w = int(input("Enter the width of the parking field:"))
    h = int(input("Enter the height of the parking field:"))
    # what types of machines we can have
    mashini = ["TOY","BMW","TES","KIA","HYU", None]
    #randomization and compilation of the field honestly I study python a month and only one book and knowledge of java I did not have enough and I went to google || there was a lot of errors of absence = int(...)
    matrica_mashin = [[mashini[random.randint(0, 5)] for j in range(h)] for i in range(w)]
    #now a beautiful output that I removed after the next task
    print(matrica_mashin)

    for row in matrica_mashin:
        for col in row:
            print(col, end=" ")
        print()

    print("SECOND")
    sec(matrica_mashin)

    print("THIRD")
    thi(matrica_mashin)
    print("EXTRA")

    extra(matrica_mashin,w,h)

def sec(matrica_mashin):

    for row in matrica_mashin:
        tes_v_stroke = 0
        for col in row:
            if col == "TES":
                tes_v_stroke += 1
        print(row, end=" ")
        print(tes_v_stroke)


    #second step of counting only now odd columns through operator % ==

    for i in range(1, len(matrica_mashin[0]), 2):
        # starting with the first odd column index 1 you can get a list of column elements
        column = [row[i] for row in matrica_mashin]
        count = column.count(None)
        print(f" {i} is {count} None")

    print(f"Number of odd columns: {len(matrica_mashin[0]) // 2}")

        #create for each row its parameters to be more accurate before each line



def thi(matrica_mashin):
    groups = {"TOY":0, "BMW":0, "TES":0, "KIA":0, "HYU":0, None:0}
    for row in matrica_mashin2:
        for col in row:
            if col == "TOY":
                groups["TOY"] += 1
            elif col == "BMW":
                groups["BMW"] += 1
            elif col == "TES":
                groups["TES"] += 1
            elif col == "KIA":
                groups["KIA"] += 1
            elif col == "HYU":
                groups["HYU"] += 1
            else:
                groups[None] += 1
    print(groups)
    #sorting ez
    sorted_groups = sorted(groups.items(), key=lambda x: x[1], reverse=True)
    print("Top 3 Brands in the Parking Lot:")
    print(sorted_groups[0])
    print(sorted_groups[1])
    print(sorted_groups[2])

    fou(matrica_mashin,groups)

def fou(matrica_mashin,groups):
    kakiyeTolkoV = []
    #3we do the same as with the first matrix and make statistics
    groupsInSecMat = {"TOY":0, "BMW":0, "TES":0, "KIA":0, "HYU":0, None:0}
    for row in matrica_mashin2:
        for col in row:
            if col == "TOY":
                groupsInSecMat["TOY"] += 1
            elif col == "BMW":
                groupsInSecMat["BMW"] += 1
            elif col == "TES":
                groupsInSecMat["TES"] += 1
            elif col == "KIA":
                groupsInSecMat["KIA"] += 1
            elif col == "HYU":
                groupsInSecMat["HYU"] += 1
            else:
                groupsInSecMat[None] += 1

#further goes the comparison of the first and the second on the existence of these or other values

    if groups["TOY"] > 0:
        if groupsInSecMat["TOY"] == 0:
            kakiyeTolkoV.append("TOY")
    if groups["BMW"] > 0:
        if groupsInSecMat["BMW"] == 0:
            kakiyeTolkoV.append("BMW")
    if groups["TES"] > 0:
        if groupsInSecMat["TES"] == 0:
            kakiyeTolkoV.append("TES")
    if groups["KIA"] > 0:
        if groupsInSecMat["KIA"] == 0:
            kakiyeTolkoV.append("KIA")
    if groups["HYU"] > 0:
        if groupsInSecMat["HYU"] == 0:
            kakiyeTolkoV.append("HYU")
    if groups[None] > 0:
        if groupsInSecMat[None] == 0:
            kakiyeTolkoV.append(None)

    print(kakiyeTolkoV)



    obaPolya = []

    if groups["TOY"] > 0:
        if groupsInSecMat["TOY"] > 0:
            obaPolya.append("TOY")
    if groups["BMW"] > 0:
        if groupsInSecMat["BMW"] > 0:
            obaPolya.append("BMW")
    if groups["TES"] > 0:
        if groupsInSecMat["TES"] > 0:
            obaPolya.append("TES")
    if groups["KIA"] > 0:
        if groupsInSecMat["KIA"] > 0:
            obaPolya.append("KIA")
    if groups["HYU"] > 0:
        if groupsInSecMat["HYU"] > 0:
            obaPolya.append("HYU")
    if groups[None] > 0:
        if groupsInSecMat[None] > 0:
            obaPolya.append(None)

    print(obaPolya)

def extra(matrica_mashin,w,h):
    #3selection of different options of output and I decided also to take our two fields with a check to fit the sizes
    newMartix = [[0 for j in range(h)] for i in range(w)]
    countCrashes = 0;
    crashes = []
    if w==10:
        if h == 8:
            for row in range(len(matrica_mashin)):
                for col in range(len(matrica_mashin[row])):
                    if matrica_mashin[row][col] == None:
                        if matrica_mashin2[row][col] == None:
                            newMartix[row][col] = None
                        if matrica_mashin2[row][col] != None:
                            newMartix[row][col] = matrica_mashin2[row][col]

                    if matrica_mashin2[row][col] == None:
                        if matrica_mashin[row][col] != None:
                            newMartix[row][col] = matrica_mashin[row][col]

                    if matrica_mashin[row][col] != None:
                        if matrica_mashin2[row][col] != None:
                            newMartix[row][col] = "X"
                            countCrashes += 1
                            crashes.append((row,col))
                            crashes.append("|")
    print(newMartix)
    print(countCrashes)
    print(crashes)

if __name__ == "__main__":
   main()