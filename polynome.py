from expression import Expression


class Polynome(Expression):
    """Polynome represente par une liste de coefficients [a0, a1, a2, ...]."""

    def __init__(self, coefficients : list[float]) :
        self.coefficients = coefficients 
    
    def evaluer(self, x : float) -> float :
        resultat = 0
        for degre, coeff in enumerate(self.coefficients) :
            resultat += coeff * (x ** degre)
        return resultat 
    #prend degrés et coefficients par terme et calcule resultat du polynome en x

    def deriver(self) -> "Polynome" : 
        if len(self.coefficients) <= 1 :
            return Polynome([0])
    #degré 0 = constante = dérivée 0
        
        derivee_coeffs = []
        for degre, coeff in enumerate(self.coefficients) :
            if degre > 0 :
                derivee_coeffs.append(degre * coeff)

        return Polynome(derivee_coeffs)
    #Si le degré n'est pas 0, retourne le nouveau coeff et polynome dérivé



    def __str__(self) -> str:
        termes = [] 
        for degre, coeff in enumerate(self.coefficients):
            if coeff == 0:
                continue
            if degre == 0:
                terme = f"{coeff}"
            elif degre == 1:
                terme = f"{coeff}x"
            else:
                terme = f"{coeff}x^{degre}"
                
            termes.append(terme)
        
        if not termes:
            return "0"
        
        termes = list(reversed(termes))
        
        resultat = termes[0]
        
        for terme in termes[1:]:
            if terme.startswith("-"):
                resultat += " - " + terme[1:]
            else:
                resultat += " + " + terme
                
        return resultat