class employee:

    def __init__(self):
        print("Creating Employee")
    def __del__(self):
        print("Destructor Called")

def CreateOB():
    obj = employee()
    print("Making Object")
    print("Function End...")
    return obj

print("calling ",CreateOB()," function")