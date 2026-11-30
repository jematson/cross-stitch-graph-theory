import random

from visualizing import *


# Generate a pattern with c total crosses and r contiguous regions
def random_pattern(c, r, dim):

    # List of sets of points
    regions = []

    # Assign r random starting points, 1 for each region
    for rindex in range(r):
        print("Region", rindex)

        can_add = False

        x = 0
        y = 0

        while not can_add:
            x = random.randint(0, dim)
            y = random.randint(0, dim)

            can_add = True

            print(" Trying", x, y)

            # Check this point doesn't touch any others
            to_check = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]


            for region in regions:

                for neighbor in to_check:
                    if neighbor in region:
                        print(" Nope", x, y, "touches region")
                        can_add = False
                        break
        
        regions.append({(x, y)})

    # Add remaining crosses to random regions
    for cindex in range(c-r):
        can_add = False

        while not can_add:

            region_index = random.randint(0, r)
            region_to_grow = list(regions[region_index])

            # pick random point from this region
            pindex = random.randint(0, region_to_grow.len())

            (x, y) = region_to_grow[pindex]

            potential_adds = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

            can_add = True

            print(" Trying", x, y)

            # Check this point doesn't touch any others
            


            for region in regions:

                for neighbor in to_check:
                    if neighbor in region:
                        print(" Nope", x, y, "touches region")
                        can_add = False
                        break
        
        regions.append({(x, y)})



    return list(set().union(*regions))


def main():
    crosses = 50
    regions = 30
    dim = 30

    pattern = random_pattern(crosses, regions, dim)

    visualize_from_crosses(pattern, "blue", dim+1)



if __name__ == "__main__":
    main()
