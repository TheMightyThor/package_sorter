def sort(width, height, length, mass):
    volume = width * height * length
    is_bulky = (volume >= 1000000) or (width >= 150) or (height >= 150) or (length >= 150)
    is_heavy = mass >= 20
    
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    assert sort(10, 10, 10, 5) == "STANDARD"
    assert sort(100, 100, 100, 5) == "SPECIAL"
    assert sort(10, 10, 10, 25) == "SPECIAL"
    assert sort(150, 10, 10, 5) == "SPECIAL"
    assert sort(100, 100, 100, 25) == "REJECTED"
    assert sort(150, 10, 10, 25) == "REJECTED"
    
    print("All test cases passed!")
