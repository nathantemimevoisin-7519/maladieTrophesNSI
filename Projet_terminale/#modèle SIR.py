#modèle SIR
import numpy as np
class modeleSIR:
    def __init__(self,N,i0,beta,gamma):#N : nb habitants, i0 : nb personnes infectés au debut de l'épidémie, beta : proba tomber malade, gamma : proba de mourir/guerir
        self.nbHab = N
        self.S = N-i0
        self.I = i0
        self.R = 0
        self.beta = beta
        self.gamma = gamma
        self.epidemieFinie = False
    def __str__(self):
        return  f"S = {self.S}M, I = {self.I}M, R = {self.R}M, pourcentage infectés = {round(self.I/self.nbHab*100,1)}%"
    def actualisationSIR(self):
        nouveauxI = np.random.binomial(self.S,self.beta* self.I/self.nbHab)
        nouveauxR = np.random.binomial(self.I, self.gamma)
        self.S -= nouveauxI
        self.I = self.I + nouveauxI - nouveauxR
        self.R += nouveauxR
        if self.I == 0:
            self.epidemieFinie = True
        return self.S,self.I,self.R
    def simul(self,temps):
        t = 0
        while t < temps and not self.epidemieFinie:
            t+=1
            self.actualisationSIR()
            print('temps :',t,',',self)
        if self.epidemieFinie:
            print('temps :',t,',','Epidémie finie : S = ',self.S,',R = ',self.R)

villeT = modeleSIR(45,0.5,0.375,0.125)#N,i0,beta,gamma => N : nb habitants, i0 : nb personnes infectés au debut de l'épidémie, beta : proba tomber malade, gamma : proba de mourir/guerir
print(villeT)
villeT.simul(16)
