from collections import defaultdict
from typing import TypeVar

T = TypeVar("T")


def colour_map(
    adjacency_matrix: dict[T, list[T]], indegrees: dict[T, int]
) -> dict[T, int]:
    colours = {}
    regions = sorted(adjacency_matrix, key=lambda x: indegrees[x], reverse=True)

    def can_apply_colours(num_colours: int, region_index: int = 0) -> bool:
        if region_index == len(regions):
            return True
        region = regions[region_index]
        for colour in range(num_colours):
            for neighbour in adjacency_matrix[region]:
                if colours.get(neighbour) == colour:
                    break
            else:
                colours[region] = colour
                if can_apply_colours(num_colours, region_index + 1):
                    return True
                del colours[region]
        return False

    for i in range(1, len(regions) + 1):
        if can_apply_colours(i):
            return colours
    return {}


if __name__ == "__main__":
    edges = (
        ("AL", "FL"),
        ("AL", "GA"),
        ("AL", "MS"),
        ("AL", "TN"),
        ("AR", "LA"),
        ("AR", "MO"),
        ("AR", "MS"),
        ("AR", "OK"),
        ("AR", "TN"),
        ("AR", "TX"),
        ("AZ", "CA"),
        ("AZ", "NM"),
        ("AZ", "NV"),
        ("AZ", "UT"),
        ("CA", "NV"),
        ("CA", "OR"),
        ("CO", "KA"),
        ("CO", "NE"),
        ("CO", "NM"),
        ("CO", "OK"),
        ("CO", "UT"),
        ("CO", "WY"),
        ("CT", "MA"),
        ("CT", "NY"),
        ("CT", "RI"),
        ("DC", "MD"),
        ("DC", "VA"),
        ("DE", "MD"),
        ("DE", "NJ"),
        ("DE", "PA"),
        ("FL", "GA"),
        ("GA", "NC"),
        ("GA", "SC"),
        ("GA", "TN"),
        ("IA", "IL"),
        ("IA", "MN"),
        ("IA", "MO"),
        ("IA", "NE"),
        ("IA", "SD"),
        ("IA", "WI"),
        ("ID", "ID"),
        ("ID", "MT"),
        ("ID", "NV"),
        ("ID", "UT"),
        ("ID", "WY"),
        ("IL", "IN"),
        ("IL", "MO"),
        ("IL", "WI"),
        ("IN", "KY"),
        ("IN", "MI"),
        ("KA", "MO"),
        ("KA", "NE"),
        ("KA", "OK"),
        ("KY", "MO"),
        ("KY", "OH"),
        ("KY", "TN"),
        ("KY", "VA"),
        ("KY", "WV"),
        ("LA", "MS"),
        ("LA", "TX"),
        ("MA", "NH"),
        ("MA", "NY"),
        ("MA", "RI"),
        ("MA", "VT"),
        ("MD", "PA"),
        ("MD", "VA"),
        ("MD", "WV"),
        ("ME", "NH"),
        ("MI", "OH"),
        ("MI", "WI"),
        ("MN", "ND"),
        ("MN", "SD"),
        ("MN", "WI"),
        ("MO", "NE"),
        ("MO", "OK"),
        ("MO", "TN"),
        ("MS", "TN"),
        ("MT", "ND"),
        ("MT", "SD"),
        ("MT", "WY"),
        ("NC", "SC"),
        ("NC", "TN"),
        ("NC", "VA"),
        ("ND", "SD"),
        ("NE", "SD"),
        ("NE", "WY"),
        ("NJ", "NY"),
        ("NJ", "PA"),
        ("NM", "OK"),
        ("NM", "TX"),
        ("NV", "OR"),
        ("NV", "UT"),
        ("NY", "PA"),
        ("NY", "VT"),
        ("OH", "PA"),
        ("OH", "WV"),
        ("OK", "TX"),
        ("OR", "WA"),
        ("PA", "WV"),
        ("SD", "WY"),
        ("TN", "VA"),
        ("UT", "WY"),
        ("VA", "WV"),
        ("ID", "OR"),
        ("IN", "OH"),
        ("NH", "VT"),
    )
    adjacency_matrix = defaultdict(list)
    indegrees = {}
    for a, b in edges:
        adjacency_matrix[a].append(b)
        adjacency_matrix[b].append(a)
        indegrees[a] = indegrees.get(a, 0) + 1
        indegrees[b] = indegrees.get(a, 0) + 1
    mapping = colour_map(adjacency_matrix, indegrees)
    reverse_index = defaultdict(list)
    for region, colour in mapping.items():
        reverse_index[colour].append(region)

    for colour, regions in reverse_index.items():
        print(f"Colour {colour}: {regions}")
    print(f"Total colours: {max(mapping.values()) + 1}")
