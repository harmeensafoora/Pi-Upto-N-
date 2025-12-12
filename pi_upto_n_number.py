import math
def generate_pi():
    pi = math.pi

    n = int(input("how many numbers do you want of pi after the decimal point: "))
    print(f"{pi:{n}.{n+1}}")

if __name__ == "__main__":
    generate_pi()
