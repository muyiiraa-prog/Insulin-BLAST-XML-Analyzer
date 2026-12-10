from Bio.Blast import NCBIXML

with open("insulin.xml") as result_handle:

    blast_record = NCBIXML.read(result_handle)

    print("INSULIN BLAST ANALYSIS")
    print("=" * 50)

    for alignment in blast_record.alignments[:5]:

        print("\nProtein:")
        print(alignment.title)

        for hsp in alignment.hsps[:1]:

            print("Score:", hsp.score)
            print("E-value:", hsp.expect)
            print("Alignment Length:", hsp.align_length)
