#include <bits/stdc++.h>
using namespace std;

int doThing(int x){
    int out = 0;
    int win = x;
    int los = 0;
    int tempLos = 0;
    while (win > 1 || los >1){
        out+=win/2;
        tempLos+=win/2;
        win-=tempLos;
        out+=los/2;
        los-=los/2;
        los+=tempLos;
        tempLos=0;
    }

    return out+1;
}

int main() {
	int t; cin >> t;
    for (int i = 0; i < t; i++){
        int x; cin >> x;
        cout << doThing(x) << '\n';
    }
}
