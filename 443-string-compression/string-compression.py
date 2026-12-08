class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        i = j = 0
        count = 0
        fake = chars[:]
        fake.append(None)
        k = 0
        while j < len(fake):
            if fake[i] == fake[j]:
                j += 1
                count += 1
            else:
                chars[k] = fake[i]
                k += 1

                if count > 1:
                    for digit in str(count):
                        chars[k] = digit
                        k += 1
                count = 0
                i = j
        
        return k