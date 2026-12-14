#include <stdio.h>
#include <stdlib.h>
#include <stdnoreturn.h>
#include <string.h>

typedef struct {
  int number;
  int amount;
} Entry;

char **read_lines(const char *path, int *count) {
  FILE *f = fopen(path, "r");
  char **lines = NULL;
  int n = 0, cap = 0;
  char buf[4096];
  while (fgets(buf, sizeof buf, f)) {
    if (n == cap) {
      cap = cap ? cap * 2 : 16;
      lines = realloc(lines, (cap + 1) * sizeof(char *));
    }
    buf[strcspn(buf, "\n")] = 0;
    lines[n++] = strdup(buf);
  }
  lines[n] = NULL;
  fclose(f);
  *count = n;
  return lines;
}

void add_entry(Entry *entries, int *n, int number, int amount) {
  entries[*n].number = number;
  entries[*n].amount = amount;
  (*n)++;
}

int find(Entry *entries, int n, int number) {
  for (int i = 0; i < n; i++)
    if (entries[i].number == number)
      return i;
  return -1; // not found
}

int compare(const void *a, const void *b) {
  const Entry *x = a;
  const Entry *y = b;
  return y->amount - x->amount;
}

int findLargest(Entry *entries, int n) {
  if (n < 3) {
    return 0;
  }
  qsort(entries, n, sizeof(Entry), compare);

  for (int i = 0; i < n; i++)
    return (int)(entries[0].number * entries[1].number * entries[2].number);
}

int findLowest(Entry *entries, int n) {
  if (n < 3) {
    return 0;
  }
  qsort(entries, n, sizeof(Entry), compare);

  return (int)(entries[n - 1].number * entries[n - 2].number *
               entries[n - 3].number);
}

int main() {
  const char *fileName = "testidata.txt";
  int count;
  char **lines = read_lines(fileName, &count);

  Entry *entries = malloc(count * sizeof(Entry));
  int n = 0;
  for (int i = 0; i < count; i++) {
    int a = atoi(lines[i]);
    if (i + 1 < count) {
      int b = atoi(lines[i + 1]);
      int idx = find(entries, n, b);
      if (idx == -1)
        add_entry(entries, &n, b, 1);
      else
        entries[idx].amount += 1;
    }
  }
  printf("Largest Result: %d\n", findLargest(entries, n));
  printf("Lowest Result: %d\n", findLowest(entries, n));
  return 0;
}

// jos uusi numero, lisää listaan. jos b = a, numeron amounttiin lisätään +1,
// jos b != a ja b ei ole listassa, lisää listaan. b = b + 1, repeat
