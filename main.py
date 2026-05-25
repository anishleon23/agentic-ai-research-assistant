from workflows.graph import app


result = app.invoke({
    "topic": "AI antenna optimization using reinforcement learning"
})


print("\n" + "="*80)
print("RESEARCH PLAN")
print("="*80)

print(result["plan"])


print("\n" + "="*80)
print("FILTERED RESEARCH PAPERS")
print("="*80)

for idx, paper in enumerate(result["papers"], start=1):

    print(f"\nPAPER {idx}")

    print("\nTITLE:")
    print(paper["title"])

    print("\nAUTHORS:")
    print(", ".join(paper["authors"]))

    print("\nPDF URL:")
    print(paper["pdf_url"])


print("\n" + "="*80)
print("DOWNLOADED PDF PATHS")
print("="*80)

for path in result["pdf_paths"]:
    print(path)


print("\n" + "="*80)
print("PAPER SUMMARIES")
print("="*80)

for idx, summary in enumerate(result["summaries"], start=1):

    print(f"\nSUMMARY {idx}")
    print(summary)


print("\n" + "="*80)
print("RESEARCH GAPS")
print("="*80)

print(result["gaps"])