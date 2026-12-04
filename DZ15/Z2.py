class History:
    def __init__(self, actions):
        self._actions = list(actions)

    def __iter__(self):
        return HistoryStep(self._actions)


class HistoryStep:
    def __init__(self, actions):
        self._actions = actions
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._actions):
            raise StopIteration
        action = self._actions[self._index]
        self._index += 1
        return action    