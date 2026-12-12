---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 72 & Bài dịch số 69"
slug: "09-tieng-anh-qua-cac-bai-toan-72"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 531
month: 9
year: 2021
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/531/09-tieng-anh-qua-cac-bai-toan-72/
---

## BÀI SỐ 72

**PROBLEM.** *Show, by induction, that*
$$1^2 - 2^2 + 3^2 - 4^2 + \dots + (-1)^{n+1} n^2 = (-1)^{n+1}\frac{n(n + 1)}{2} \quad (1),$$
*where $n$ is an arbitrary positive integer.*

**Solution.** For $n = 1$, it is clear that (1) holds. Both sides are equal to $1$.

Suppose that (1) holds for $n = k$, i.e.
$$1^2 - 2^2 + \dots + (-1)^{k+1} k^2 = (-1)^{k+1}\frac{k(k + 1)}{2} \quad (2).$$

We need to show that (1) holds for $n = k + 1$. Consider
$$S = 1^2 - 2^2 + \dots + (-1)^{k+1} k^2 + (-1)^{k+2}(k + 1)^2.$$

From (2), we have
$$S = (-1)^{k+1}\frac{k(k + 1)}{2} + (-1)^{k+2}(k + 1)^2.$$

Hence
$$S = (-1)^{k+1}(k + 1)\left(\frac{k}{2} - (k + 1)\right) = (-1)^{k+1}(k + 1)\left(\frac{k - 2k - 2}{2}\right),$$
or
$$S = (-1)^{k+2}\frac{(k + 1)(k + 2)}{2}.$$

We have shown that (1) also holds for $n = k + 1$. By induction principle, we are done.

**Question:** *Can you find another proof without using induction?*

### Từ vựng
- *induction*: qui nạp
- *principle*: nguyên lý

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

## BÀI DỊCH SỐ 69

**BÀI TOÁN.** *Có $15$ điểm được đánh dấu trên một đường tròn. Kẻ tất cả các dây cung của đường tròn nối bởi hai điểm bất kỳ trong số các điểm đã cho. Một cặp dây cung được gọi là "tự do" nếu hai dây cung này không cắt nhau và không có điểm đầu mút chung. Tìm số cặp dây cung "tự do".*

*(Chú ý: Đây là một bài toán trong kỳ thi kiểm tra đầu vào Đại học ở Singapore).*

**Lời giải.** Ta đếm số tứ giác từ $15$ điểm đã đánh dấu trên đường tròn trước. Với mỗi tứ giác sẽ có hai cặp dây cung "tự do", đó là hai cặp cạnh đối diện của tứ giác này. Do đó số cặp dây cung "tự do" cần tìm là $C_{15}^4 \times 2$.

*Nhận xét.* Nhiều bạn tại Hưng Yên, Phú Thọ, Thừa Thiên Huế, Bình Định có bài dịch tốt, gửi về Tòa soạn sớm. — *HỒ HẢI (Hà Nội)*
