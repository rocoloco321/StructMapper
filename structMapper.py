size = int(input("struct size (hex): "), 16)
with open("struct.h", "w") as struct:
    struct.write("#pragma once\n\n")
    struct.write("typedef struct\n")
    struct.write("{")
    for i in range(0,size,4):
        struct.write(f"\n    int field{i:X};")
    struct.write("\n} aStruct_t;")
