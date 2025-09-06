import random
import turtle
turtle.bgcolor("black")
seurat=turtle.Turtle()
width=5
height=7
dot_distance=25
seurat.setpos(-250,250)
seurat.penup()
list_color=["white","brown","green","blue","orange","violet","red","pink","grey","yellow","purple"]



def spiral(m,n,):
    k=0
    l=0
    f=0
    
    col=random.randint(0,10)
    seurat.color(list_color[col])
    while (k<m and l<n):
        if (f==1):
            seurat.right(90)
        for i in range(l,n):
            seurat.dot()
            seurat.forward(dot_distance)
            # print(a[k] [i], end=" ")
        k+=1
        f=1

        col=random.randint(0,10)
        seurat.color(list_color[col])
        seurat.right(90)
        for i in range(k,m):
            seurat.dot()
            seurat.forward(dot_distance)
            # print(a[i] [n-1], end=" ")
        n-=1

        seurat.right(90)
        col=random.randint(0,10)
        seurat.color(list_color[col])
        
        if k<m:
            for i in range(n-1,l-1,-1):
                seurat.dot()
                seurat.forward(dot_distance)
                # print(a[m-1] [i], end=" ")
        m-=1
        
        seurat.right(90)
        col=random.randint(0,10)
        seurat.color(list_color[col])
        if l<n:
            for i in range(m-1,k-1,-1):
                seurat.dot()
                seurat.forward(dot_distance)
                # print(a[i][l], end=" ")
            l+=1


spiral(20,20)