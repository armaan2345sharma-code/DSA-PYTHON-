class Graph:
    def __init__(self,vno):
        self.vertex_count=vno
        self.adj_matrix=[[0]*vno for e in range(vno)]
    def add_edge(self,u,v,weught=1):
        if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
            self.adj_matrix[u][v]=weught
            self.adj_matrix[v][u]=weught
        else:
            print("Invalid vertex")
    def remove_edge(self,start,end):
        if 0<=start<self.vertex_count and 0<=end<self.vertex_count:
            self.adj_matrix[start][end]=0
            self.adj_matrix[end][start]=0
        else:
            print("invalid vertex")
    def  has_edge(self,u,v):
        if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
            return self.adj_matrix!=0
        else:
            print("invalid")
    def printMat(self):
        for row_list in self.adj_matrix:
            print(" ".join(map(str,row_list)))
g=Graph(5)
g.add_edge(0,1)
g.add_edge(1,2)
g.add_edge(1,3)
g.add_edge(2,3)
g.add_edge(3,4)
g.printMat()


