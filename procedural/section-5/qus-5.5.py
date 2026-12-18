sample_sentence = "  Hello, world. This is python programming. "
stripped_sentence = sample_sentence.strip()
print(f"strip() : {stripped_sentence}")
print(f"replace() : {stripped_sentence.replace("world.","people !")}")
print(f"split() : {stripped_sentence.split(" ")}")
print(f"join(): {"-".join(sample_sentence)}")
print(f"find(): {stripped_sentence.find("python")}")
print(f"count(): {stripped_sentence.count("o")}")