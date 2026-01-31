class NEWTEST:
    
    b: int = 5

    def __init__(self, a: int) -> None:
        self.a = a
        if self.a == self.b:
            print("YOU GUESS RIGHT NUMBER.")

    def __repr__(self) -> str:
        return f"NEWTEST(a={self.a})"


a: int = 5

value = NEWTEST(a=a)
print(value)