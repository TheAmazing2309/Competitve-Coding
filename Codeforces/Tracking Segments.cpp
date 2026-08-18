#include <bits/stdc++.h>
using namespace std;

bool beautiful(vector<int>& arr, int l, int r){
	if (arr[r] - arr[l-1] >= ((r-l+1)/2)+1) return true;
	else return false;
}

vector<int> prefsum(vector<int>& l){
	vector<int> out(l.size()+1);
	out[0] = 0;
	for (int i = 1; i<l.size()+1; i++) out[i] = out[i-1] + l[i-1];
	return out;
}

int main() {

	int t; cin >> t;
	for (int i = 0; i<t; i++){
		int n, m, q; cin >> n >> m;
		vector<pair<int, int>> segs(m);
		for (int j = 0; j<m; j++){
			int l, r; cin >> l >> r;
			segs[j].first = l;
			segs[j].second = r;
		}
		cin >> q;
		vector<int> queries(q);
		for (int j = 0; j<q; j++){
			int qin; cin >> qin;
			queries[j] = qin;
		}

		int l = 0;
		int r = q-1;
		int answer = -1;
		while (l <= r){
			int mid = (r+l)/2;
			vector<int> arr(n, 0);
			for (int j = 0; j <= mid; j++) arr[queries[j]-1] = 1;
			vector<int> pref = prefsum(arr);
			bool exists = false;
			for (int j = 0; j < m; j++){
				if (beautiful(pref, segs[j].first, segs[j].second)){
					exists = true;
					break;
				}		
			}
			if (exists){ 
				r = mid - 1;
				answer = mid + 1;
			}
			else l = mid +1;
		}
		//if (l == q) cout << -1 << '\n';
		//else cout << (l + 1) << '\n';
		cout << answer << '\n';
	}

}
