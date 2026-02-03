from agent.scorer import usefulness_score

def forget(memories, threshold):
    keep = []
    delete = []

    for mem in memories:
        mem["score"] = usefulness_score(mem)
        if mem["score"] < threshold:
            delete.append(mem)
        else:
            keep.append(mem)

    return keep, delete
