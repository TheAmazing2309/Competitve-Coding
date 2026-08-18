#include <bits/stdc++.h>
using namespace std;

int main() {
	int n, k; cin >> n >> k;
	int t = (4*60)-k;
	int i = 1;
	while ((i*(i+1))/2*5<=t) i++;
	if (i<=n) cout << --i;
	else cout << n;
}
