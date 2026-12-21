import unitest
def add(a,b):
  return a+b
def sub(a,b):
  return a-b
def mul(a,b):
  return a*b
class TestCalculation(unittest, TestCases):
  def test_add(self):
    self.asserEquals(add(20,20),40)
  def test_sub(self):
    self.asserEquals(sub(60,20),40)
  def test_mul(self):
    self.asserEquals(mul(5,4),20)
  if __name__ = "__main__":
    print("Student Calculator Application")
    print("Addition:",add(20,20))
    print("Subtraction:",subtract(20,10))
    print("Multiplication:",multiply(5,4))
    print("\n Executing Automated Tests...\n")
    unittest.main(argv=['first-arg-is-ignored'],exit=False)
