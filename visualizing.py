from graphics import *
import time

def visualize(patterns, colors, maxdim):
    win = GraphWin(width = 800, height = 800)

    win.setCoords(0, maxdim, maxdim, 0)

    for graph in patterns:
        color = colors[graph]
        for vertex in patterns[graph]:
            pt1 = Point(vertex[0], vertex[1])
            pt1.setWidth
            #pt1.draw(win)
            for edge in patterns[graph][vertex]:
                pt2 = Point(edge[0], edge[1])
                #pt2.draw(win)
                line = Line(pt1, pt2)

                line.setOutline(color)
                line.setWidth(10)
                line.draw(win)

    win.getMouse()
    win.close()


def cross_parity(cross):
    """ Return true for an even parity cross, false for odd """
    return ( (cross[0] + cross[1]) % 2 ) == 0


def visualize_from_crosses(pattern, color, maxdim, linewidth=5, show_parity=False, complete_graph=None, mst=None):
    win = GraphWin(width = 800, height = 800)
    win.setCoords(0, maxdim, maxdim, 0)

    for cross in pattern:
        nw = Point(cross[0], cross[1])
        sw = Point(cross[0], cross[1] + 1)
        ne = Point(cross[0] + 1, cross[1])
        se = Point(cross[0] + 1, cross[1] + 1)

        if show_parity:
            color = "blue" if cross_parity(cross) else "green"

        under = Line(sw, ne)
        under.setOutline(color)
        under.setWidth(linewidth)
        under.draw(win)

        over = Line(nw, se)
        over.setOutline(color)
        over.setWidth(linewidth)
        over.draw(win)
    
    # Draw complete graph if provided
    if complete_graph:
        for r in complete_graph:
            edges = complete_graph[r]
            for (p1, p2) in edges:
                line = Line(Point(p1[0] + 0.5, p1[1] + 0.5), Point(p2[0] + 0.5, p2[1] + 0.5))
                line.setOutline("red")
                line.draw(win)
    
    if mst:
        for (p1, p2) in mst:
            line = Line(Point(p1[0] + 0.5, p1[1] + 0.5), Point(p2[0] + 0.5, p2[1] + 0.5))
            line.setOutline("red")
            line.draw(win)


    win.getMouse()
    win.close()



def visualize_path(patterns, maxdim, sleeptime, linewidth):
    win = GraphWin(width = 800, height = 800)

    win.setCoords(0, maxdim, maxdim, 0)

    front = True
    for edge in patterns:
        v1 = edge[0]
        v2 = edge[1]
        pt1 = Point(v1[0], v1[1])
        pt1.setWidth
        pt2 = Point(v2[0], v2[1])
        line = Line(pt1, pt2)

        if not front:
            line.setOutline("red")
            line.setWidth(linewidth)
        else:
            line.setOutline("blue")
            line.setWidth(linewidth*2)
            
        line.draw(win)
        front = not front
        time.sleep(sleeptime)

    win.getMouse()
    win.close()