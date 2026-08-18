#include <bits/stdc++.h>
using namespace std;

int main() {
	string arr;
	cin >> arr;
	int ones = 0;
	int twos = 0;
	int threes = 0;
	string out = "";
	for (int i = 0; i<arr.size(); i+=2){
		if (arr[i] == '1') ones++;
		else if (arr[i] == '2') twos++;
		else threes++;
	}
	for (int i = 0; i<ones; i++) out += "1+";	
	for (int i = 0; i<twos; i++) out += "2+";	
	for (int i = 0; i<threes; i++){
		out += "3+";
	}
	if (out[out.size()-1] == '+') out.erase(out.size()-1);
	cout << out;
}
