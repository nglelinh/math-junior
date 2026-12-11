---
layout: thtt_article
title: "Suy nghĩ về một loại toán quen thuộc"
slug: "07-suy-nghi-ve-mot-loai-toan-quen-thuoc"
section: "Diễn đàn dạy học toán"
author: "Đường Đức Hào (GV THPT Hương Khê, Hà Tĩnh)"
issue: 387
month: "09"
year: 2009
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/387/07-suy-nghi-ve-mot-loai-toan-quen-thuoc/
---

Tiếp theo bài báo *Suy nghĩ không cũ về một dạng toán không mới* đã được đăng trên Tạp chí Toán học và Tuổi trẻ số 378 (tháng 12/2008) của tác giả Hà Văn Thắng (GV THPT Yên Dũng 1, Bắc Giang), tôi nhận thấy hầu hết các bài toán về tính tổng hay chứng minh các biểu thức liên quan đến biểu thức tổ hợp mà trước đây phải sử dụng đến công cụ tích phân hoặc đạo hàm để giải thì ta chỉ dùng các công thức biến đổi thuần túy cũng có thể giải được các dạng toán trên. Phần này có thể áp dụng để giảng dạy cho học sinh khối 11 theo chương trình hiện hành.

## I. Một số kiến thức cần nhớ

$$f_1(x) = (1 + x)^{2n} = \sum_{k=0}^{2n} C_{2n}^k x^k; \qquad g_1(x) = (1 - x)^{2n} = \sum_{k=0}^{2n} C_{2n}^k (-1)^k x^k;$$

$$f_2(x) = (1 + x)^{2n+1} = \sum_{k=0}^{2n+1} C_{2n+1}^k x^k; \qquad g_2(x) = (1 - x)^{2n+1} = \sum_{k=0}^{2n+1} C_{2n+1}^k (-1)^k x^k.$$

Suy ra

$$h_1(x) = \frac{f_1(x) + g_1(x)}{2} = \sum_{k=0}^{n} C_{2n}^{2k} x^{2k}; \qquad h_2(x) = \frac{f_2(x) + g_2(x)}{2} = \sum_{k=0}^{n} C_{2n+1}^{2k} x^{2k};$$

$$p_1(x) = \frac{f_1(x) - g_1(x)}{2} = \sum_{k=1}^{n} C_{2n}^{2k-1} x^{2k-1}; \qquad p_2(x) = \frac{f_2(x) - g_2(x)}{2} = \sum_{k=0}^{n} C_{2n+1}^{2k+1} x^{2k+1};$$

$$f_1(1) = p_2(1) = 2^{2n} = \sum_{k=0}^{2n} C_{2n}^k = \sum_{k=0}^{n} C_{2n+1}^{2k+1}; \qquad h_1(1) = p_1(1) = \sum_{k=0}^{n} C_{2n}^{2k} = \sum_{k=1}^{n} C_{2n}^{2k-1} = 2^{2n-1}.$$

**Bổ đề.** Với $n, k \in \mathbb{N}^*$ và $n \ge k \ge 1$, ta có

$$k C_n^k = n C_{n-1}^{k-1}; \qquad \frac{1}{k+1} C_n^k = \frac{1}{n+1} C_{n+1}^{k+1}. \qquad \text{(Xem 12/2008).}$$

## II. Bài tập áp dụng

### ★ Thí dụ 1. *Tính tổng*

$$S_1 = \frac{1}{1 \cdot 2} C_n^0 + \frac{1}{2 \cdot 3} C_n^1 + \dots + \frac{1}{(n+1)(n+2)} C_n^n.$$

**Lời giải.** Áp dụng Bổ đề, số hạng tổng quát của $S_1$ là

$$\frac{1}{(k+1)(k+2)} C_n^k = \frac{1}{k+2}\left(\frac{1}{k+1} C_n^k\right) = \frac{1}{k+2} \cdot \frac{1}{n+1} C_{n+1}^{k+1} = \frac{1}{n+1}\left(\frac{1}{k+2} C_{n+1}^{k+1}\right) = \frac{1}{n+1} \cdot \frac{1}{n+2} C_{n+2}^{k+2}.$$

Vậy

$$S_1 = \frac{1}{(n+1)(n+2)}\left(C_{n+2}^2 + C_{n+2}^3 + \dots + C_{n+2}^{n+2}\right) = \frac{1}{(n+1)(n+2)}\left(2^{n+2} - C_{n+2}^0 - C_{n+2}^1\right) = \frac{2^{n+2} - n - 3}{(n+1)(n+2)}. \quad \square$$

### ★ Thí dụ 2. *Tính tổng*

$$S_2 = 1 \cdot 2 \cdot 3 \cdot C_n^3 + 2 \cdot 3 \cdot 4 \cdot C_n^4 + \dots + (n-2)(n-1)n C_n^n.$$

**Lời giải.** Áp dụng Bổ đề nhiều lần để biến đổi số hạng tổng quát của $S_2$ như sau:

$$(k-2)(k-1)k C_n^k = (k-2)(k-1)n C_{n-1}^{k-1} = n(k-2)(n-1) C_{n-2}^{k-2} = n(n-1)(n-2) C_{n-3}^{k-3}.$$

Suy ra

$$S_2 = n(n-1)(n-2)\left(C_{n-3}^0 + C_{n-3}^1 + C_{n-3}^2 + \dots + C_{n-3}^{n-3}\right) = n(n-1)(n-2) \cdot 2^{n-3}. \quad \square$$

### ★ Thí dụ 3. *Tính tổng*

$$S_3 = \frac{1}{1 \cdot 2 \cdot 3} C_n^0 + \frac{1}{2 \cdot 3 \cdot 4} C_n^1 + \dots + \frac{1}{(n+1)(n+2)(n+3)} C_n^n.$$

**Lời giải.** Biến đổi số hạng tổng quát của $S_3$ ta có

$$\frac{1}{(k+1)(k+2)(k+3)} C_n^k = \frac{1}{(k+2)(k+3)} \cdot \frac{1}{n+1} C_{n+1}^{k+1} = \frac{1}{n+1} \cdot \frac{1}{n+2} \cdot \frac{1}{k+3} C_{n+2}^{k+2} = \frac{1}{n+1} \cdot \frac{1}{n+2} \cdot \frac{1}{n+3} C_{n+3}^{k+3}.$$

Suy ra

$$S_3 = \frac{1}{(n+1)(n+2)(n+3)}\left(C_{n+3}^3 + C_{n+3}^4 + \dots + C_{n+3}^{n+3}\right) = \frac{2^{n+3} - C_{n+3}^0 - C_{n+3}^1 - C_{n+3}^2}{(n+1)(n+2)(n+3)} = \frac{2^{n+4} - n^2 - 7n - 14}{2(n+1)(n+2)(n+3)}.$$

### ★ Thí dụ 4. *Tính tổng*

$$S_4 = C_{2n}^0 + \frac{1}{3} C_{2n}^2 + \frac{1}{5} C_{2n}^4 + \dots + \frac{1}{2n+1} C_{2n}^{2n}.$$

**Lời giải.** Ta biến đổi số hạng tổng quát của $S_4$: $\dfrac{1}{2k+1} C_{2n}^{2k} = \dfrac{1}{2n+1} C_{2n+1}^{2k+1}$. Suy ra

$$S_4 = \frac{1}{2n+1}\left(C_{2n+1}^1 + C_{2n+1}^3 + C_{2n+1}^5 + \dots + C_{2n+1}^{2n+1}\right) = \frac{p_2(1)}{2n+1} = \frac{2^{2n}}{2n+1}. \quad \square$$

### ★ Thí dụ 5. *Tính tổng*

$$S_5 = \frac{1}{2} C_{2n}^0 + \frac{1}{4} C_{2n}^2 + \frac{1}{6} C_{2n}^4 + \dots + \frac{1}{2n+2} C_{2n}^{2n}.$$

**Lời giải.** Biến đổi số hạng tổng quát của $S_5$ như sau:

$$\frac{1}{2k+2} C_{2n}^{2k} = \frac{1}{2k+2} \cdot \frac{2k+1}{2k+1} \cdot \frac{(2n+1)(2n+2)}{(2n+1)(2n+2)} C_{2n}^{2k} = \frac{2k+1}{(2n+1)(2n+2)} C_{2n+2}^{2k+2}$$

$$= \left(\frac{2k+2}{(2n+1)(2n+2)} - \frac{1}{(2n+1)(2n+2)}\right) C_{2n+2}^{2k+2} = \frac{1}{2n+1} C_{2n+1}^{2k+1} - \frac{C_{2n+2}^{2k+2}}{(2n+1)(2n+2)}.$$

Suy ra

$$S_5 = \sum_{k=0}^{n} \left(\frac{1}{2n+1} C_{2n+1}^{2k+1} - \frac{C_{2n+2}^{2k+2}}{(2n+1)(2n+2)}\right) = \frac{2^{2n}}{2n+1} - \frac{2^{2n+1} - 1}{(2n+1)(2n+2)} = \frac{n \cdot 2^{2n+1} + 1}{(2n+1)(2n+2)}. \quad \square$$

### ★ Thí dụ 6. *Chứng minh rằng*

$$S_6 = 2 C_{2n}^2 + 4 C_{2n}^4 + 6 C_{2n}^6 + \dots + 2n C_{2n}^{2n} = n \cdot 2^{2n-1}.$$

**Lời giải.** Vận dụng bổ đề trên ta có $2k C_{2n}^{2k} = 2n C_{2n-1}^{2k-1}$. Do đó

$$S_6 = 2n\left(C_{2n-1}^1 + C_{2n-1}^3 + C_{2n-1}^5 + \dots + C_{2n-1}^{2n-1}\right) = 2n \cdot 2^{2n-2} = n \cdot 2^{2n-1}. \quad \square$$

### ★ Thí dụ 7. *Tính tổng*

$$S_7 = \frac{2^2}{2} C_{2n}^1 + \frac{2^4}{4} C_{2n}^3 + \frac{2^6}{6} C_{2n}^5 + \dots + \frac{2^{2n}}{2n} C_{2n}^{2n-1}.$$

**Lời giải.** Ta có $\dfrac{2^{2k}}{2k} C_{2n}^{2k-1} = 2^{2k} \dfrac{1}{2k} C_{2n}^{2k-1} = 2^{2k} \dfrac{1}{2n+1} C_{2n+1}^{2k}$. Suy ra

$$S_7 = \frac{1}{2n+1}\left(\sum_{k=1}^{n} C_{2n+1}^{2k} 2^{2k}\right) = \frac{1}{2n+1}\left(h_2(2) - C_{2n+1}^0\right) = \frac{3(3^{2n} - 1)}{2(2n+1)}. \quad \square$$

### ★ Thí dụ 8. *Chứng minh rằng*

$$S_8 = 1 \cdot 2^2 C_{2n}^2 + 2 \cdot 2^4 C_{2n}^4 + 3 \cdot 2^6 C_{2n}^6 + \dots + n \cdot 2^{2n} C_{2n}^{2n} = n(3^{2n-1} + 1).$$

**Lời giải.** Ta biến đổi số hạng tổng quát như sau: $k \cdot 2^{2k} C_{2n}^{2k} = 2^{2k-1} \cdot 2k C_{2n}^{2k} = 2^{2k-1} \cdot 2n C_{2n-1}^{2k-1}$. Do đó

$$S_8 = 2n\left(C_{2n-1}^1 2^1 + C_{2n-1}^3 2^3 + \dots + C_{2n-1}^{2n-1} 2^{2n-1}\right) = 2n \cdot \frac{(1 + 2)^{2n-1} - (1 - 2)^{2n-1}}{2} = n(3^{2n-1} + 1). \quad \square$$

## III. Bài tập vận dụng

**Bài 1.** Cho $0 < a < b$, $n \in \mathbb{N}^*$. Chứng minh rằng

$$\frac{b - a}{1} C_n^0 + \frac{b^2 - a^2}{2} C_n^1 + \frac{b^3 - a^3}{3} C_n^2 + \frac{b^4 - a^4}{4} C_n^3 + \dots + \frac{b^{n+1} - a^{n+1}}{n+1} C_n^n = \frac{(1 + b)^{n+1} - (1 + a)^{n+1}}{n+1}.$$

**Bài 2.** Cho $a > 0$, $n \in \mathbb{N}^*$. Hãy tính tổng

$$1 \cdot 2 C_{n+1}^1 + 3 \cdot 4 \cdot a^2 C_{n+1}^2 + 5 \cdot 6 \cdot a^4 C_{n+1}^3 + 7 \cdot 8 \cdot a^6 C_{n+1}^4 + \dots + (2n+1)(2n+2) a^{2n} C_{n+1}^{n+1}.$$
