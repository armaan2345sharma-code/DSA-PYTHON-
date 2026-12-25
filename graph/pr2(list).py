class Graph:
    def __init__(self,vno):
        self.vno_cout=vno
        self.adjList={v:[] for v in range(vno)}
    def addEdge(self,v,u,weight=1):
        if 0<=u<self.vno_cout and 0<=v<self.vno_cout:
            self.adjList[u].append((v,weight))
            self.adjList[v].append((u,weight))
        else:
            print("you entered the wrong parameters")
    def removeEdge(self,v,u):
        if 0<=u<self.vno_cout and 0<=v<self.vno_cout:
            self.adjList[u]=[(vertex,weight) for vertex ,weight in self.adjList[u] if vertex !=v]
            self.adjList[v]=[(vertex,weight) for vertex,weight in self.adjList[v] if vertex !=u]
        else:
            print("you entered the wrong parameter ")
    def hasEdge(self,v,u):
        if 0<=u<self.vno_cout and 0<=v<self.vno_cout:
            return any(vertex==v for vertex,weight in self.adjList[u])
        else:
            print("you entered the wrong parameter ")
    def printGraph(self):
        for vertex in self.adjList:
            print(f"v{vertex} : {self.adjList[vertex]}")
k=Graph(5)
k.addEdge(0,1,5)
k.addEdge(0,2,3)    
k.addEdge(1,3,2)
k.addEdge(1,4,6)
k.printGraph()
    
    
    

        