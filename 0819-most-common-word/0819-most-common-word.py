class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        banned_set = set(banned)
        paragraph1 = paragraph.lower()
        count = {}
        pattern = r"[,.!?;'\s]+"
        words = re.split(pattern, paragraph1)
        for i in range(len(words)):
            if words[i] not in banned_set and words[i] != "":
                if words[i] not in count:
                    count[words[i]] = 1
                else:
                    count[words[i]] += 1
            else:
                continue
        highest = max(count, key=count.get)
        return highest