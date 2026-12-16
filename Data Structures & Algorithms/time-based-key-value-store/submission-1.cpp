class TimeMap {
public:
    unordered_map<string, vector<pair<int, string>>> mp;
    
    void set(string key, string value, int timestamp) {
        mp[key].push_back({timestamp, value});
    }
    
    string get(string key, int timestamp) {
        if (mp.find(key) == mp.end()) return "";
        auto it = upper_bound(mp[key].begin(), mp[key].end(), make_pair(timestamp, string(127, 'z')));
        if (it == mp[key].begin()) return "";
        return prev(it)->second;
    }
};
