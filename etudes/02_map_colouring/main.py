from collections import defaultdict
from typing import TypeVar

T = TypeVar("T")


def colour_map(adjacency_matrix: dict[T, list[T]]) -> dict[T, int]:
    colours = {}
    regions = sorted(adjacency_matrix)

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
    edges = [
        ["AL", "FL"],
        ["AL", "GA"],
        ["AL", "MS"],
        ["AL", "TN"],
        ["AR", "LA"],
        ["AR", "MO"],
        ["AR", "MS"],
        ["AR", "OK"],
        ["AR", "TN"],
        ["AZ", "CA"],
        ["AZ", "CO"],
        ["AZ", "NV"],
        ["AZ", "NM"],
        ["AZ", "UT"],
        ["CA", "NV"],
        ["CA", "OR"],
        ["CO", "KS"],
        ["CO", "NE"],
        ["CO", "NM"],
        ["CO", "OK"],
        ["CO", "UT"],
        ["CO", "WY"],
        ["CT", "MA"],
        ["CT", "NY"],
        ["CT", "RI"],
        ["DC", "MD"],
        ["DC", "VA"],
        ["DE", "MD"],
        ["DE", "NJ"],
        ["DE", "PA"],
        ["FL", "GA"],
        ["GA", "NC"],
        ["GA", "SC"],
        ["GA", "TN"],
        ["IA", "IL"],
        ["IA", "MN"],
        ["IA", "MO"],
        ["IA", "NE"],
        ["IA", "SD"],
        ["IA", "WI"],
        ["ID", "MT"],
        ["ID", "NV"],
        ["ID", "OR"],
        ["ID", "UT"],
        ["ID", "WA"],
        ["ID", "WY"],
        ["IL", "IN"],
        ["IL", "KY"],
        ["IL", "MO"],
        ["IL", "WI"],
        ["IN", "KY"],
        ["IN", "MI"],
        ["IN", "OH"],
        ["KS", "MO"],
        ["KS", "NE"],
        ["KS", "OK"],
        ["KY", "MO"],
        ["KY", "OH"],
        ["KY", "TN"],
        ["KY", "VA"],
        ["KY", "WV"],
        ["LA", "MS"],
        ["LA", "TX"],
        ["MA", "NH"],
        ["MA", "NY"],
        ["MA", "RI"],
        ["MA", "VT"],
        ["MD", "PA"],
        ["MD", "VA"],
        ["MD", "WV"],
        ["ME", "NH"],
        ["MI", "OH"],
        ["MI", "WI"],
        ["MN", "ND"],
        ["MN", "SD"],
        ["MN", "WI"],
        ["MO", "NE"],
        ["MO", "OK"],
        ["MO", "TN"],
        ["MS", "TN"],
        ["MT", "ND"],
        ["MT", "SD"],
        ["MT", "WY"],
        ["NC", "SC"],
        ["NC", "TN"],
        ["NC", "VA"],
        ["ND", "SD"],
        ["NE", "SD"],
        ["NH", "VT"],
        ["NJ", "NY"],
        ["NJ", "PA"],
        ["NM", "OK"],
        ["NM", "TX"],
        ["NV", "OR"],
        ["NV", "UT"],
        ["NY", "PA"],
        ["NY", "VT"],
        ["OH", "PA"],
        ["OH", "WV"],
        ["OK", "TX"],
        ["PA", "WV"],
        ["SD", "WY"],
        ["TN", "VA"],
        ["UT", "WY"],
        ["VA", "WV"],
    ]
    adjacency_matrix = defaultdict(list)
    for a, b in edges:
        adjacency_matrix[a].append(b)
        adjacency_matrix[b].append(a)
    mapping = colour_map(adjacency_matrix)
    reverse_index = defaultdict(list)
    for region, colour in mapping.items():
        reverse_index[colour].append(region)

    for colour, regions in reverse_index.items():
        print(f"{colour}: colour {regions}")
    print(f"Total colours: {max(mapping.values()) + 1}")
