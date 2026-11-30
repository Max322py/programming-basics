def rle(encoding_rle):
    encoding = ""
    i = 0

    while i < len(encoding_rle):
        if encoding_rle[i].isdigit():
            count = int(encoding_rle[i])
            symbol = encoding_rle[i + 1]
            encoding += symbol * count
            i += 2
        else:
            encoding += encoding_rle[i]
            i += 1
    return encoding

def read_sequences():
    proteins = []
    with open("sequences.txt", "r", encoding="utf-8") as file:
        for line in file:
            protein, organism, sequence = line.strip().split("\t")
            proteins.append({
                "protein": protein,
                "organism": organism,
                "sequence": rle(sequence)
            })
    return proteins

def search(proteins, sequence):
    results = []
    for protein in proteins:
        if sequence in protein["sequence"]:
            results.append(protein)
    return results

def diff(proteins, name1, name2):
    sequence1 = None
    sequence2 = None
    for protein in proteins:
        if protein["protein"] == name1:
            sequence1 = protein["sequence"]

        if protein["protein"] == name2:
            sequence2 = protein["sequence"]
    if sequence1 is None or sequence2 is None:
        return None

    difference = 0

    for i in range(min(len(sequence1), len(sequence2))):
        if sequence1[i] != sequence2[i]:
            difference += 1
    difference += abs(len(sequence1) - len(sequence2))
    return difference

def mode(proteins, name):
    for protein in proteins:
        if protein["protein"] == name:
            sequence = protein["sequence"]
            break
    else:
        return None

    counts = {}

    for amino_acid in sequence:
        if amino_acid in counts:
            counts[amino_acid] += 1
        else:
            counts[amino_acid] = 1

    maximum = max(counts.values())
    best = min(amino_acid for amino_acid in counts if counts[amino_acid] == maximum)
    return best, maximum

def main():
    proteins = read_sequences()
    output = []

    output.append("Talerchyk Maxim")
    output.append("Genetic Searching")

    number = 0

    with open("commands.txt", "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            parts = [part.strip() for part in line.split("\t")]
            command = parts[0]
            number += 1
            if command == "search":
                parts[1] = rle(parts[1])

            output.append("-" * 74)
            output.append(f"{number:03d}   " + "   ".join(parts))

            if command == "search":
                results = search(proteins, parts[1])

                output.append("organism\t\t\tprotein")

                if results:
                    for protein in results:
                        output.append(
                            protein["organism"] + "\t\t" +
                            protein["protein"]
                        )
                else:
                    output.append("NOT FOUND")

            elif command == "diff":
                name1 = parts[1]
                name2 = parts[2]
                result = diff(proteins, name1, name2)
                output.append("amino-acids difference:")
                if result is None:
                    missing = []
                    if not any(p["protein"] == name1 for p in proteins):
                        missing.append(name1)
                    if not any(p["protein"] == name2 for p in proteins):
                        missing.append(name2)
                    output.append("MISSING: " + ", ".join(missing))
                else:
                    output.append(str(result))
            elif command == "mode":
                name = parts[1]
                result = mode(proteins, name)
                output.append("amino-acid occurs:")
                if result is None:
                    output.append("MISSING: " + name)
                else:
                    output.append(result[0] + "          " + str(result[1]))
    output.append("-" * 74)
    with open("genedata.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(output) + "\n")
main()