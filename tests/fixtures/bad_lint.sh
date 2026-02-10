#!/bin/bash
# ShellCheck should flag issues here.

name=$1
echo $name

cd /tmp
ls

if [ -z $name ]; then
  echo "no name"
fi
