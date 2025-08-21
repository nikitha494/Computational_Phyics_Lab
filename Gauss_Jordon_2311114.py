#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 06:00:21 2025

@author: nikitha
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 18:07:48 2025

@author: nikitha
"""
#Name: Nikitha Kumaraguru Roll Number: 2311114
#Code for solving Linear equations using Gauss Jordan method

#Question1 

def read_matrix(filename):
    with open(filename,'r') as f:
        matrix=[]
        for line in f:
            row=[int(num) for num in line .strip().split()]
            matrix.append(row)
    return matrix

#print('M is',M)
#print('N is',N)
def augment_matrix(M, N):
    Aug=[]
    for i in range(len(M)):
        row= M[i]+[N[i]]
        Aug.append(row)
    return (Aug)


def Gauss_Jordan(X):
    n=len(X)

    for k in range(0,n):
        if (X[k][k]==0):
            for i in range(k+1,n):
                if X[i][k]!=0:
                    X[k],X[i]=X[i],X[k]
                    break
                #The 0 row is exchanged so that its not a11
        #print(X)
       
        p=X[k][k]
        for j in range(k,n+1):
            X[k][j] /= p
        #print(X)
        #The diagonal elements are made 1
            
        for i in range(n):
            if (i!=k):
                f=X[i][k]
                for j in range(k,n+1):
                    X[i][j]-= f*X[k][j]
        #All the other terms in the column are made 0
    L=[]
    for i in range(0,n):
        L.append(X[i][n])
    #The last term of each row is the solution.
    return (L)

#M = [[0,2,5],[3,-1,2],[1,-1,3]]
#N = [1,-2,3]
M=read_matrix('asgn0_matA')
N=read_matrix('asgn0_matB')
N=N[0]
#Since N is a 1x3 matrix only the first row is taken as the entire matrix
X = augment_matrix(M, N)
#print(X)
s= Gauss_Jordan(X)
print("The solutions to the linear equations are", s)

#Question 2
M=read_matrix('6x6Matrix')
N=read_matrix('1x6Matrix')
N=N[0]
X = augment_matrix(M, N)
#print(X)
s= Gauss_Jordan(X)
print("The solutions to the linear equations are", s)

##################################################################
#The solutions to the linear equations are [-2.0, -2.0, 1.0]
#The solutions to the linear equations are [-1.7618170439978567, 0.8962280338740136, 4.051931404116157, -1.6171308025395428, 2.041913538501914, 0.15183248715593495]
##################################################################

