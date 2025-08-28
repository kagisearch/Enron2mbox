#!/usr/bin/env python

import email
import sys
import os
from email.policy import default

class MboxReader:
  def __init__(self, filename):
    self.handle = open(filename, 'rb')
    assert self.handle.readline().startswith(b'From ')

  def __enter__(self):
    return self

  def __exit__(self, exc_type, exc_value, exc_traceback):
    self.handle.close()

  def __iter__(self):
    return iter(self.__next__())

  def __next__(self):
    lines = []
    while True:
      line = self.handle.readline()
      if line == b'' or line.startswith(b'From '):
        yield email.message_from_bytes(b''.join(lines), policy=default)
        if line == b'':
          break
        lines = []
        continue
      lines.append(line)


if __name__ == '__main__':
  path = sys.argv[1]
  is_verbose = len(sys.argv) > 2 and sys.argv[2].lower() in ['--verbose', '-v']
  try:
    for leaf in os.listdir(path):
      full_path = os.path.join(path, leaf)
      print(leaf)
      with MboxReader(full_path) as mbox:
        for message in mbox:
          if is_verbose:
            print(message.as_string())
          else:
            pass
    sys.exit(0)
  except Exception as err:
    print(err)
    sys.exit(1)
