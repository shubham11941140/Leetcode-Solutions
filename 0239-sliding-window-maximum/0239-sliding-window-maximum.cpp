class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        int size = nums.size();
        priority_queue<int, vector<int>> maxheap;
        unordered_map<int, int> removed_num;
        vector<int> ans;

        for (int i = 0; i < k; i++)
        {
            maxheap.push(nums[i]);
        }

        ans.push_back(maxheap.top()); // O(log(k))

        for (int i = k; i < size; i++)
        {
            int num_add = nums[i];
            int num_remove = nums[i - k];
            removed_num[num_remove]++;
            maxheap.push(num_add);

            while (!maxheap.empty() && removed_num[maxheap.top()])
            {
                removed_num[maxheap.top()]--;
                maxheap.pop();
            }

            ans.push_back(maxheap.top());

        }
        return ans;

    }
};