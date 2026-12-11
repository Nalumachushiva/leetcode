class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """

        stack = []
        idx = 0
        char = temp = ''
        counter = 0

        while idx < len(path):
            if path[idx] == '/':
                if stack and stack[-1] != '/':
                    stack.append('/')
                if char:
                    stack.append(char)
                    stack.append('/')
                    char = ''

            idx += 1

            while idx < len(path) and path[idx] != '/':
                char += path[idx]
                idx += 1

            counter = char.count('.')

            if counter == 2 and char == '..':
                if stack:
                    stack.pop()
                    stack.pop()
                char = ''

            elif counter == 1 and char == '.':
                char = ''

            counter = 0

            if char and idx >= len(path):
                stack.append(char)
                stack.append('/')
                char = ''

        if stack:
            stack.pop()

        return '/' + ''.join(stack)