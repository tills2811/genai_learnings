// largest number

// function findLargest(arr) {
//   if (arr.length == 0) {
//     return false;
//   }

//   let largestNo = arr[0];
//   for (i = 0; i < arr.length; i++) {
//     // console.log(arr[i]);

//     if (arr[i] > largestNo) {
//       largestNo = arr[i];
//     }
//   }
//   return largestNo;
// }

// function findLargest(arr) {
//   if (arr.length === 0) {
//     return false;
//   }

//   let largestNo = arr[0];

//   for (i = 0; i < arr.length; i++) {
//     if (arr[i] > largestNo) {
//       largestNo = arr[i];
//     }
//   }
//   return largestNo;
// }
// console.log(findLargest([2, 5, 6, 8, 11, 55, 33]));

//Palindrome
// function isPalindrome(str) {
//   for (let i = 0; i < str.length / 2; i++) {
//     if (str[i] !== str[str.length - 1 - i]) {
//       return false;
//     }
//   }
//   return true;
// }

// // Example
// console.log(isPalindrome("madam")); // true
// console.log(isPalindrome("hello")); // false

// Anagram
// function isAnagram(str1, str2) {
//   if (str1.length !== str2.length) return false;

//   let count = {};

//   for (let char of str1) {
//     console.log(char);
//     count[char] = (count[char] || 0) + 1;
//     console.log(count);
//   }

//   for (let char of str2) {
//     if (!count[char]) return false;
//     count[char]--;
//   }

//   return true;
// }

// // // Example
// console.log(isAnagram("listen", "silent")); // true
// console.log(isAnagram("hello", "world")); // false

// reverse array
// function reverseArray(arr) {
//   for (let left = 0, right = arr.length - 1; left < right; left++, right--) {
//     [arr[left], arr[right]] = [arr[right], arr[left]];
//   }
//   return arr;
// }

// console.log(reverseArray([1, 2, 3, 4])); // [4, 3, 2, 1]

// function findSecondLargest(arr) {
//   if (arr.length < 2) return null;

//   let first = -Infinity;
//   let second = -Infinity;

//   for (let num of arr) {
//     if (num > first) {
//       second = first;
//       first = num;
//     } else if (num > second && num !== first) {
//       second = num;
//     }
//   }

//   return second === -Infinity ? null : second;
// }

// console.log(findSecondLargest([10, 5, 8, 20, 15])); // 15

// function findSecondLargest(arr) {
//   if (arr.lenth < 2) {
//     return "Array should have minimum 2 elements";
//   }

//   let firstLargest = -Infinity;
//   let secondLargest = -Infinity;
//   for (let i = 0; i < arr.length; i++) {
//     if (arr[i] > firstLargest) {
//       secondLargest = firstLargest;
//       firstLargest = arr[i];
//     } else if (arr[i] > secondLargest && arr[i] != firstLargest) {
//       secondLargest = arr[i];
//     }
//   }
//   return secondLargest;
// }

// let arr = [2, 5, 7, 1, 10, 22, 12, 21, 22];

// let result = findSecondLargest(arr);
// console.log(result);\

// function findDuplicate(arr) {
//   let seen = new Set();

//   for (let num of arr) {
//     if (seen.has(num)) {
//       return num;
//     }
//     seen.add(num);
//   }

//   return null;
// }

// console.log(findDuplicate([1, 3, 4, 2, 3])); // 3
