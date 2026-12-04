

def decorator(func):

  def wrapper(*args , **kwarg):

    print("Before function")

    result = func(*args , **kwarg)

    print("After function")

    return result

  return wrapper



@decorator
def add(a,b):
  return a + b


result = add(10,20)
print(result)