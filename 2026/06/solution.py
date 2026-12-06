# given an adjcency list that isn't filled out
# find the center of a graph by pruning nodes wiht least connections and recalculating
# links are undirected

with open('input') as f:
    adj_list = {}
    for line in f.readlines():
        root, links = line.strip().split('-')
        root = int(root)
        links = map(int, links.split(','))
        links = set(links)
        if root in adj_list:
            adj_list[root] = adj_list[root] | links
        else:
            adj_list[root] = links
        for link in links:
            if link in adj_list:
                adj_list[link] = adj_list[link] | set([root])
            else:
                adj_list[link] = set([root])

    # calculate the degree of each node
    # then find minimum degree
    # take all nodes of that degree and remove from graph
    # repeat until graph is only one node
    # could maintain a list of degree of all nodes and then subtract value of linked nodes from adj list 
    # make a seperate array that is just the degree, find min value, filter that list to make a list to
    # iterate over then rescan the array for a new min 
    # lazy solution if center is always most links could be to just take the highest degree node
    # looking over the input it seems that the most degrees anything has is 4, so that shortcut wont work

    degrees = {k: len(v) for k, v in adj_list.items()}
    while len(degrees) > 1:
        min_degree = min(degrees.values())
        to_purge = [k for k, d in degrees.items() if d == min_degree]
        for k in to_purge:
            del degrees[k]
        for k in to_purge:
            for dest in adj_list[k]:
                if dest in degrees:
                    degrees[dest] -= 1

    print(next(iter(degrees)))
    # use adj list to look up connected nodes and decrese their degree
    # as you purge each node, set its degree to 0 or remove it from the degree list


    
