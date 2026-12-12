---
layout: thtt_article
title: "Sử dụng tổng các lũy thừa để giải bài toán tìm số dư khi chia một lũy thừa cho một số nguyên tố"
slug: "su-dung-tong-cac-luy-thua-tim-so-du-chia-so-nguyen-to"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An) – Nguyễn Thị Thúy Bình (GV THCS Nghi Ân, TP. Vinh, Nghệ An)"
issue: 575
month: 5
year: 2025
magazine_pages: "1–5, 12"
pages: "1–5, 12"
lang: vi
permalink: /thtt/575/su-dung-tong-cac-luy-thua-tim-so-du-chia-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Khi gặp bài toán tìm số dư trong phép chia một lũy thừa cho một số nguyên tố, chúng ta thường sử dụng đồng dư thức. Với mục đích giúp đối tượng học sinh lớp 6, 7 dễ dàng hơn trong việc tiếp cận dạng toán này chúng tôi xin trao đổi với bạn đọc phương pháp sử dụng tổng các lũy thừa viết theo quy luật để giải các bài toán liên quan đến tìm số dư khi chia một lũy thừa cho một số nguyên tố. Sau đây là một số thí dụ minh họa.

**Bài toán 1.** *Tìm số dư khi chia:*

a) $2^{2012}$ cho $7$;

b) $3^{2015}$ cho $7$.

**Lời giải.**

a) *Phân tích:* Ta có $2^3 - 1 = 7 \mathrel{\vdots} 7$ và $2012$ chia cho $3$ dư $2$, từ đó ta có lời giải sau:

Gọi $A = 2^2 + 2^5 + 2^8 + \dots + 2^{2006} + 2^{2009}$. Ta có:

$$8A - A = (2^5 + 2^8 + 2^{11} + \dots + 2^{2009} + 2^{2012}) - (2^2 + 2^5 + 2^8 + \dots + 2^{2006} + 2^{2009})$$

$$\Leftrightarrow 7A = 2^{2012} - 2^2 \Rightarrow 2^{2012} = 7A + 4.$$

Vì tổng $A$ là số tự nhiên nên $7A \mathrel{\vdots} 7$ suy ra $2^{2012}$ chia cho $7$ dư $4$.

b) *Phân tích:* Ta có $3^6 - 1 = 728 = 7 \cdot 104 \mathrel{\vdots} 7$ và $2015$ chia cho $6$ dư $5$, từ đó ta có lời giải sau:

Gọi $B = 3^5 + 3^{11} + 3^{17} + \dots + 3^{2003} + 3^{2009}$. Ta có:

$$729B - B = (3^{11} + 3^{17} + 3^{23} + \dots + 3^{2009} + 3^{2015}) - (3^5 + 3^{11} + 3^{17} + \dots + 3^{2003} + 3^{2009})$$

$$\Leftrightarrow 728B = 3^{2015} - 3^5 \Rightarrow 3^{2015} = 728B + 3^5 = 7 \cdot 104B + 34 \cdot 7 + 5 = 7(104B + 34) + 5.$$

Vì tổng $B$ là số tự nhiên nên $7(104B + 34) \mathrel{\vdots} 7$. Do đó $3^{2015}$ chia cho $7$ dư $5$.

**Nhận xét.**

1) Câu b) chúng ta đã sử dụng kết quả $3^6 - 1 = 729 - 1 = 728 \mathrel{\vdots} 7$. Tuy nhiên việc tính toán $3^6 = 729$ cũng khá khó khăn. Ta nhận thấy rằng $3^3 + 1 = 28 \mathrel{\vdots} 7$. Từ đó ta có lời giải khác cho câu b) như sau:

Gọi $C = 3^2 - 3^5 + 3^8 - 3^{11} + \dots + 3^{2006} - 3^{2009} + 3^{2012}$.

$$27C + C = (3^5 - 3^8 + 3^{11} - 3^{14} + \dots + 3^{2009} - 3^{2012} + 3^{2015}) + (3^2 - 3^5 + 3^8 - 3^{11} + \dots + 3^{2006} - 3^{2009} + 3^{2012})$$

$$\Leftrightarrow 28C = 3^{2015} + 3^2 \Rightarrow 3^{2015} = 28C - 3^2 = 7 \cdot 4C - 14 + 5 = 7(4C - 2) + 5.$$

Vì tổng $C$ là số nguyên nên $7(4C - 2) \mathrel{\vdots} 7$. Vậy $3^{2015}$ chia cho $7$ dư $5$.

2) Từ cách giải của bài toán 1 ta có thể nêu các bước giải dạng toán tìm số dư khi chia $a^n$ cho một số nguyên tố $p$ như sau:

- **Bước 1:** Tìm số tự nhiên $k$ nhỏ nhất khác $0$ sao cho $(a^k - 1) \mathrel{\vdots} p$.
- **Bước 2:** Tìm số dư khi chia $n$ cho $k$ (giả sử $n$ chia cho $k$ dư $r$, trong đó $0 \le r < k$).
- **Bước 3:** Gọi $A = a^r + a^{r+k} + a^{r+2k} + \dots + a^{n-2k} + a^{n-k}$, từ đó tính được $(a^k - 1)A = a^k A - A = a^n - a^r \Rightarrow a^n = (a^k - 1)A + a^r$. Vì $(a^k - 1) \mathrel{\vdots} p$ nên suy ra số dư khi chia $a^n$ cho số nguyên tố $p$ bằng số dư khi chia $a^r$ cho $p$.

**Lưu ý.** Trường hợp tính toán để tìm số tự nhiên $k$ nhỏ nhất khác $0$ sao cho $(a^k - 1) \mathrel{\vdots} p$ mà gặp khó khăn trong tính toán thì ta có thể tìm số tự nhiên $k$ nhỏ nhất sao cho $(a^k + 1) \mathrel{\vdots} p$. Khi đó ta chọn biểu thức

$$A = a^r - a^{r+k} + a^{r+2k} - a^{r+3k} + \dots + a^{n-2k} - a^{n-k}.$$

Từ đó tính được $(a^k + 1)A = a^k A + A = a^r - a^n \Rightarrow a^n = -(a^k + 1)A + a^r$. Vì $(a^k + 1) \mathrel{\vdots} p$ nên suy ra số dư khi chia $a^n$ cho số nguyên tố $p$ bằng số dư khi chia $a^r$ cho $p$.

3) Thực tế khi cho học sinh áp dụng cách giải như thí dụ 1, chúng tôi thấy rằng nó phù hợp hơn cho đối tượng học sinh lớp 6, 7. Ngoài ra chúng ta có thể giải được các bài toán dạng này bằng cách sử dụng kết quả tổng quát sau đây.

**Bài toán 2.** *Chứng tỏ rằng:*

a) $(a^n - 1) \mathrel{\vdots} (a - 1)$ với $a, n \in \mathbb{N}^*$ và $a \ne 1$.

b) $(a^{2n+1} + 1) \mathrel{\vdots} (a + 1)$ với $a, n \in \mathbb{N}^*$.

c) $(a^{2n} - 1) \mathrel{\vdots} (a + 1)$ với $a, n \in \mathbb{N}^*$.

**Lời giải.**

a) Gọi $A = 1 + a + a^2 + a^3 + \dots + a^{n-2} + a^{n-1}$. Ta có:

$$aA - A = (a + a^2 + a^3 + a^4 + \dots + a^{n-1} + a^n) - (1 + a + a^2 + a^3 + \dots + a^{n-2} + a^{n-1})$$

$$\Leftrightarrow (a - 1)A = a^n - 1.$$

Vì tổng $A$ là số tự nhiên nên $(a^n - 1) \mathrel{\vdots} (a - 1)$.

b) Gọi $B = 1 - a + a^2 - a^3 + \dots + a^{2n-2} - a^{2n-1} + a^{2n}$. Ta có:

$$aB + B = (a - a^2 + a^3 - a^4 + \dots + a^{2n-1} - a^{2n} + a^{2n+1}) + (1 - a + a^2 - a^3 + \dots + a^{2n-2} - a^{2n-1} + a^{2n})$$

$$\Leftrightarrow (a + 1)B = a^{2n+1} + 1.$$

Vì tổng $B$ là số nguyên nên $(a^{2n+1} + 1) \mathrel{\vdots} (a + 1)$.

c) Gọi $C = 1 - a + a^2 - a^3 + \dots + a^{2n-2} - a^{2n-1}$. Ta có:

$$aC + C = (a - a^2 + a^3 - a^4 + \dots + a^{2n-1} - a^{2n}) + (1 - a + a^2 - a^3 + \dots + a^{2n-2} - a^{2n-1})$$

$$\Leftrightarrow (a + 1)C = 1 - a^{2n}.$$

Vì tổng $C$ là số nguyên nên $(a^{2n} - 1) \mathrel{\vdots} (a + 1)$.

**Nhận xét.** Bằng cách áp dụng bài toán 2 ta có cách giải khác cho bài toán 1 như sau:

a) Ta có: $2^{2012} = 4(2^{2010} - 1) + 4 = 4\left[(2^3)^{670} - 1\right] + 4$.

Mà $\left[(2^3)^{670} - 1\right] \mathrel{\vdots} (2^3 - 1) = 7$, từ đó suy ra $2^{2012}$ chia cho $7$ dư $4$.

b) Ta có: $3^{2015} = 3^2(3^{2013} + 1) - 9 = 9\left[(3^3)^{671} + 1\right] - 14 + 5$.

Theo bài toán 2b ta có $\left[(3^3)^{671} + 1\right] \mathrel{\vdots} (3^3 + 1) = 28$ và $28 \mathrel{\vdots} 7$. Do đó $\left[(3^3)^{671} + 1\right] \mathrel{\vdots} 7$. Từ đó suy ra $3^{2015}$ chia cho $7$ dư $5$.

**Bài toán 3.** *Tìm số dư khi chia:*

a) $4^{2011}$ cho $7$; b) $5^{2017}$ cho $7$; c) $9^{2012}$ cho $7$;

d) $2^{201}$ cho $13$; e) $3^{205}$ cho $13$; f) $8^{2001}$ cho $13$.

**Lời giải.**

a) *Cách 1.* Gọi $A = 4 + 4^4 + 4^7 + \dots + 4^{2005} + 4^{2008}$. Ta có:

$$64A - A = (4^4 + 4^7 + 4^{10} + \dots + 4^{2008} + 4^{2011}) - (4 + 4^4 + 4^7 + \dots + 4^{2005} + 4^{2008})$$

$$\Leftrightarrow 63A = 4^{2011} - 4 \Rightarrow 4^{2011} = 63A + 4.$$

Vì tổng $A$ là số tự nhiên nên $4^{2011}$ chia cho $7$ dư $4$.

*Cách 2.* Ta có:

$$4^{2011} = 4(4^{2010} - 1) + 4 = 4\left[(4^3)^{670} - 1\right] + 4.$$

Theo bài toán 2a ta có $\left[(4^3)^{670} - 1\right] \mathrel{\vdots} (4^3 - 1) = 63$ và $63 \mathrel{\vdots} 7$. Từ đó suy ra $4^{2011}$ chia cho $7$ dư $4$.

b) *Cách 1.* Gọi $B = 5 - 5^4 + 5^7 - 5^{10} + \dots + 5^{2011} - 5^{2014}$. Ta có:

$$125B + B = (5^4 - 5^7 + 5^{10} - 5^{13} + \dots + 5^{2014} - 5^{2017}) + (5 - 5^4 + 5^7 - 5^{10} + \dots + 5^{2011} - 5^{2014})$$

$$\Leftrightarrow 126B = 5 - 5^{2017} \Rightarrow 5^{2017} = 5 - 126B.$$

Vì tổng $B$ là số nguyên nên $126B \mathrel{\vdots} 7$. Vậy $5^{2017}$ chia cho $7$ dư $5$.

*Cách 2.* Ta có:

$$5^{2017} = 5^4(5^{2013} + 1) - 5^4 = 5^4\left[(5^3)^{671} + 1\right] - 7 \cdot 90 + 5.$$

Theo bài toán 2b ta có $(5^3)^{671} + 1 \mathrel{\vdots} (5^3 + 1) = 126$ và $126 = 7 \cdot 18 \mathrel{\vdots} 7$. Do đó $(5^3)^{671} + 1 \mathrel{\vdots} 7$. Từ đó suy ra $5^{2017}$ chia cho $7$ dư $5$.

*Cách 3.* Ta có:

$$5^{2017} = 5(5^{2016} - 1) + 5 = 5\left[(5^3)^{672} - 1\right] + 5.$$

Theo bài toán 2c ta có $\left[(5^3)^{672} - 1\right] \mathrel{\vdots} (5^3 + 1) = 126$ và $126 = 7 \cdot 18 \mathrel{\vdots} 7$. Do đó $\left[(5^3)^{672} - 1\right] \mathrel{\vdots} 7$. Từ đó suy ra $5^{2017}$ chia cho $7$ dư $5$.

c) *Cách 1.* Gọi $C = 9^2 + 9^5 + 9^8 + \dots + 9^{2006} + 9^{2009}$. Ta có:

$$729C - C = (9^5 + 9^8 + 9^{11} + \dots + 9^{2009} + 9^{2012}) - (9^2 + 9^5 + 9^8 + \dots + 9^{2006} + 9^{2009})$$

$$\Leftrightarrow 728C = 9^{2012} - 9^2 \Rightarrow 9^{2012} = 728C + 9^2 = 7(104C + 11) + 4.$$

Vì tổng $C$ là số tự nhiên nên $7(104C + 11) \mathrel{\vdots} 7$. Do đó $9^{2012}$ chia cho $7$ dư $4$.

*Cách 2.* Ta có:

$$9^{2012} = 9^2(9^{2010} - 1) + 9^2 = 81\left[(9^3)^{670} - 1\right] + 7 \cdot 11 + 4.$$

Theo bài toán 2a ta có $(9^3)^{670} - 1 \mathrel{\vdots} (9^3 - 1) = 728$ và $728 = 7 \cdot 104 \mathrel{\vdots} 7$. Từ đó suy ra $9^{2012}$ chia cho $7$ dư $4$.

d) *Cách 1.* Gọi $D = 2^3 - 2^9 + 2^{15} - 2^{21} + \dots + 2^{183} - 2^{189} + 2^{195}$.

$$64D + D = (2^9 - 2^{15} + 2^{21} - 2^{27} + \dots + 2^{189} - 2^{195} + 2^{201}) + (2^3 - 2^9 + 2^{15} - 2^{21} + \dots + 2^{183} - 2^{189} + 2^{195})$$

$$\Leftrightarrow 65D = 2^{201} + 2^3 \Rightarrow 2^{201} = 65D - 2^3 = 13(5D - 1) + 5.$$

Vì tổng $D$ là số nguyên nên suy ra $2^{201}$ chia cho $13$ dư $5$.

*Cách 2.* Ta có:

$$2^{201} = 2^3(2^{198} + 1) - 2^3 = 8\left[(2^6)^{33} + 1\right] - 13 + 5.$$

Theo bài toán 2b ta có $\left[(2^6)^{33} + 1\right] \mathrel{\vdots} (2^6 + 1) = 65$ và $65 \mathrel{\vdots} 13$. Từ đó suy ra $2^{201}$ chia cho $13$ dư $5$.

e) *Cách 1.* Gọi $E = 3 + 3^4 + 3^7 + \dots + 3^{199} + 3^{202}$. Ta có:

$$27E - E = (3^4 + 3^7 + 3^{10} + \dots + 3^{202} + 3^{205}) - (3 + 3^4 + 3^7 + \dots + 3^{199} + 3^{202})$$

$$\Leftrightarrow 26E = 3^{205} - 3 \Rightarrow 3^{205} = 26E + 3.$$

Vì tổng $E$ là số tự nhiên nên $3^{205}$ chia cho $13$ dư $3$.

*Cách 2.* Ta có $3^{205} = 3(3^{204} - 1) + 3 = 3\left[(3^3)^{68} - 1\right] + 3$.

Theo bài toán 2a ta có $\left[(3^3)^{68} - 1\right] \mathrel{\vdots} (3^3 - 1) = 26$ và $26 \mathrel{\vdots} 13$. Do đó $\left[(3^3)^{68} - 1\right] \mathrel{\vdots} 13$. Từ đó suy ra $3^{205}$ chia cho $13$ dư $3$.

f) *Cách 1.* Gọi $F = 8 - 8^3 + 8^5 - 8^7 + \dots + 8^{1997} - 8^{1999}$. Ta có:

$$64F + F = (8^3 - 8^5 + 8^7 - 8^9 + \dots + 8^{1999} - 8^{2001}) + (8 - 8^3 + 8^5 - 8^7 + \dots + 8^{1997} - 8^{1999})$$

$$\Leftrightarrow 65F = 8 - 8^{2001} \Rightarrow 8^{2001} = 8 - 65F.$$

Vì tổng $F$ là số nguyên nên $8^{2001}$ chia cho $13$ dư $8$.

*Cách 2.* Ta có:

$$8^{2001} = 8(8^{2000} - 1) + 8 = 8\left[(8^2)^{1000} - 1\right] + 8.$$

Theo bài toán 2c ta có $\left[(8^2)^{1000} - 1\right] \mathrel{\vdots} (8^2 + 1) = 65$ và $65 \mathrel{\vdots} 13$. Từ đó suy ra $8^{2001}$ chia cho $13$ dư $8$.

**Nhận xét.** Ở bài toán 1 và bài toán 3 chúng ta thấy việc tìm số tự nhiên $k$ nhỏ nhất khác $0$ sao cho $(a^k - 1) \mathrel{\vdots} p$ hoặc $(a^k + 1) \mathrel{\vdots} p$ cũng khá dễ dàng. Tuy nhiên trường hợp cơ số lớn thì công việc đó sẽ rất khó khăn. Chúng ta có thể giải quyết được vấn đề đó bằng cách sử dụng kết quả tổng quát sau đây:

**Bài toán 4.** *Chứng tỏ rằng:*

a) $(a^n - b^n) \mathrel{\vdots} (a - b)$ với $a, b, n \in \mathbb{N}$ và $a > b$.

b) $(a^{2n} - b^{2n}) \mathrel{\vdots} (a + b)$ với $a, b, n \in \mathbb{N}$.

c) $(a^{2n+1} + b^{2n+1}) \mathrel{\vdots} (a + b)$ với $a, b, n \in \mathbb{N}$.

**Chứng minh.**

a) Gọi $A = a^{n-1} + a^{n-2}b + a^{n-3}b^2 + \dots + a^2 b^{n-3} + a b^{n-2} + b^{n-1}$. Ta có:

$$aA = a^n + a^{n-1}b + a^{n-2}b^2 + \dots + a^3 b^{n-3} + a^2 b^{n-2} + a b^{n-1};$$

$$bA = a^{n-1}b + a^{n-2}b^2 + a^{n-3}b^3 + \dots + a^2 b^{n-2} + a b^{n-1} + b^n.$$

Suy ra: $(a - b)A = aA - bA = a^n - b^n$. Vì tổng $A$ là số tự nhiên nên $(a^n - b^n) \mathrel{\vdots} (a - b)$.

b) Gọi $B = a^{2n-1} - a^{2n-2}b + a^{2n-3}b^2 - a^{2n-4}b^3 + \dots + a^3 b^{2n-4} - a^2 b^{2n-3} + a b^{2n-2} - b^{2n-1}$. Ta có:

$$aB = a^{2n} - a^{2n-1}b + a^{2n-2}b^2 - a^{2n-3}b^3 + \dots + a^4 b^{2n-4} - a^3 b^{2n-3} + a^2 b^{2n-2} - a b^{2n-1};$$

$$bB = a^{2n-1}b - a^{2n-2}b^2 + a^{2n-3}b^3 - a^{2n-4}b^4 + \dots + a^3 b^{2n-3} - a^2 b^{2n-2} + a b^{2n-1} - b^{2n}.$$

Từ đó suy ra $(a + b)B = a^{2n} - b^{2n}$. Vì tổng $B$ là số nguyên nên $(a^{2n} - b^{2n}) \mathrel{\vdots} (a + b)$.

c) Gọi $C = a^{2n} - a^{2n-1}b + a^{2n-2}b^2 - a^{2n-3}b^3 + \dots + a^4 b^{2n-4} - a^3 b^{2n-3} + a^2 b^{2n-2} - a b^{2n-1} + b^{2n}$. Ta có:

$$aC = a^{2n+1} - a^{2n}b + a^{2n-1}b^2 - a^{2n-2}b^3 + \dots + a^5 b^{2n-4} - a^4 b^{2n-3} + a^3 b^{2n-2} - a^2 b^{2n-1} + a b^{2n};$$

$$bC = a^{2n}b - a^{2n-1}b^2 + a^{2n-2}b^3 - a^{2n-3}b^4 + \dots + a^4 b^{2n-3} - a^3 b^{2n-2} + a^2 b^{2n-1} - a b^{2n} + b^{2n+1}.$$

Từ đó suy ra $(a + b)C = a^{2n+1} + b^{2n+1}$. Vì tổng $C$ là số nguyên nên $(a^{2n+1} + b^{2n+1}) \mathrel{\vdots} (a + b)$.

**Nhận xét.**

1) Từ bài toán 4a ta suy ra được: $a^n - b^n = (a - b)k \Rightarrow a^n = (a - b)k + b^n$ ($k \in \mathbb{N}^*$).

2) Từ bài toán 4b ta suy ra được: $a^{2n} - b^{2n} = (a + b)k \Rightarrow a^{2n} = (a + b)k + b^{2n}$ ($k \in \mathbb{Z}$).

3) Từ bài toán 4c ta suy ra được: $a^{2n+1} + b^{2n+1} = (a + b)k \Rightarrow a^{2n+1} = (a + b)k - b^{2n+1}$ ($k \in \mathbb{Z}$).

**Bài toán 5.** *Tìm số dư khi chia:*

a) $116^{234}$ cho $7$; b) $3337^{2345}$ cho $7$.

**Lời giải.**

a) *Cách 1.* Vì $116$ chia cho $7$ dư $4$ nên $(116 - 4) \mathrel{\vdots} 7$, đến đây ta áp dụng kết quả $a^n = (a - b)k + b^n$ ta có được lời giải như sau: Ta có $4^{234} = \left[(4^3)^{78} - 1\right] + 1$. Mà $\left[(4^3)^{78} - 1\right] \mathrel{\vdots} (4^3 - 1) = 63$ nên $4^{234}$ chia cho $7$ dư $1$ (1).

Mặt khác: $116^{234} = (116 - 4)k + 4^{234} = 7 \cdot 16k + 4^{234}$ ($k \in \mathbb{N}^*$) (2).

Từ (1) và (2) suy ra $116^{234}$ chia cho $7$ dư $1$.

*Cách 2.* Vì $116$ chia cho $7$ dư $4$ nên $116 + 3 = 119 \mathrel{\vdots} 7$, đến đây ta áp dụng kết quả $a^{2n} = (a + b)k + b^{2n}$ ta có được lời giải như sau: Ta có $3^{234} = \left[(3^3)^{78} - 1\right] + 1$. Mà $\left[(3^3)^{78} - 1\right] \mathrel{\vdots} (3^3 + 1) = 28$ nên $3^{234}$ chia cho $7$ dư $1$ (1).

Mặt khác: $116^{234} = (116 + 3)k + 3^{234} = 7 \cdot 17k + 3^{234}$ ($k \in \mathbb{N}^*$) (2). Từ (1) và (2) suy ra $116^{234}$ chia cho $7$ dư $1$.

b) *Cách 1.* Vì $3337$ chia cho $7$ dư $5$ nên $(3337 - 5) \mathrel{\vdots} 7$, đến đây ta áp dụng kết quả $a^n = (a - b)k + b^n$ ta có được lời giải như sau: Ta có:

$$5^{2345} = 5^2(5^{2343} + 1) - 5^2 = 5^2\left[(5^3)^{781} + 1\right] - 28 + 3.$$

Mà $\left[(5^3)^{781} + 1\right] \mathrel{\vdots} (5^3 + 1) = 126 = 7 \cdot 18$, nên $5^{2345}$ chia cho $7$ dư $3$ (1). Mặt khác:

$$3337^{2345} = (3337 - 5)k + 5^{2345} = 7 \cdot 476k + 5^{2345} \quad (k \in \mathbb{N}^*) \quad (2).$$

Từ (1) và (2) suy ra $3337^{2345}$ chia cho $7$ dư $3$.

*Cách 2.* Vì $3337$ chia cho $7$ dư $5$ nên $(3337 + 2) \mathrel{\vdots} 7$, đến đây ta áp dụng kết quả $a^{2n+1} = (a + b)k - b^{2n+1}$ ta có được lời giải như sau:

Ta có: $2^{2345} = 2^2(2^{2343} - 1) + 4 = 2^2\left[(2^3)^{781} - 1\right] + 4$.

Mà $\left[(2^3)^{781} - 1\right] \mathrel{\vdots} (2^3 - 1) = 7$, từ đó suy ra $2^{2345}$ chia cho $7$ dư $4$ (1). Mặt khác:

$$3337^{2345} = (3337 + 2)k - 2^{2345} = 7 \cdot 477k - 2^{2345} \quad (k \in \mathbb{N}^*) \quad (2).$$

Từ (1) và (2) suy ra $3337^{2345}$ chia cho $7$ dư $3$.

**Bài toán 6.** *Tìm số dư khi chia:*

a) $3333^{2345}$ cho $13$; b) $3284^{2024}$ cho $31$.

**Lời giải.**

a) Ta có:

$$5^{2345} = 5(5^{2344} - 1) + 5 = 5\left[(5^2)^{1172} - 1\right] + 5.$$

Mà $\left[(5^2)^{1172} - 1\right] \mathrel{\vdots} (5^2 + 1) = 26$, từ đó suy ra $5^{2345}$ chia cho $13$ dư $5$ (1). Mặt khác, áp dụng kết quả $a^n = (a - b)k + b^n$ ta có:

$$3333^{2345} = (3333 - 5)k + 5^{2345} = 13 \cdot 256k + 5^{2345} \quad (k \in \mathbb{N}^*) \quad (2).$$

Từ (1) và (2) suy ra $3333^{2345}$ chia cho $13$ dư $5$.

b) Ta có: $2^{2024} = 2^4\left[(2^5)^{404} - 1\right] + 2^4$. Mà $\left[(2^5)^{404} - 1\right] \mathrel{\vdots} (2^5 - 1) = 31$, từ đó suy ra $2^{2024}$ chia cho $31$ dư $16$ (1). Mặt khác, áp dụng kết quả $a^{2n} = (a + b)t + b^{2n}$ ta có:

$$3284^{2024} = (3284 + 2)k + 2^{2024} = 31 \cdot 106k + 2^{2024} \quad (k \in \mathbb{N}^*) \quad (2).$$

Từ (1) và (2) suy ra $3284^{2024}$ chia cho $31$ dư $16$.

**Bài toán 7.** *Chứng tỏ rằng $(2222^{5555} + 5555^{2222}) \mathrel{\vdots} 7$.*

**Lời giải.** Ta có:

$$3^{5555} = 3^2(3^{5553} + 1) - 3^2 = 9\left[(3^3)^{1851} + 1\right] - 14 + 5.$$

Mà $\left[(3^3)^{1851} + 1\right] \mathrel{\vdots} (3^3 + 1) = 28$, từ đó suy ra $3^{5555}$ chia cho $7$ dư $5$ (1). Lại có:

$$4^{2222} = 4^2(4^{2220} - 1) + 4^2 = 4^2\left[(4^3)^{740} - 1\right] + 16,$$

mà $\left[(4^3)^{740} - 1\right] \mathrel{\vdots} (4^3 - 1) = 63$, từ đó suy ra $4^{2222}$ chia cho $7$ dư $2$ (2). Mặt khác, áp dụng kết quả $a^n = (a - b)k + b^n$ ta có:

$$2222^{5555} = (2222 - 3)k + 3^{5555} = 7 \cdot 317k + 3^{5555}$$

và

$$5555^{2222} = (5555 - 4)m + 4^{2222} = 7 \cdot 793m + 4^{2222} \quad (k, m \in \mathbb{N}^*) \quad (3).$$

Từ (1), (2) và (3) suy ra $(2222^{5555} + 5555^{2222}) \mathrel{\vdots} 7$.

Chúng ta tiếp tục sử dụng bài toán 2 và bài toán 4 để giải một số bài toán chia hết sau đây:

**Bài toán 8.** *Chứng minh rằng:*

a) $A = 2018^{2024} + 2032^{2024} - 1964^{2024} - 1984^{2024}$ chia hết cho $51$.

b) $B = 7 \cdot 5^{2n} + 12 \cdot 6^n$ chia hết cho $19$ với $n \in \mathbb{N}$.

c) $C = 12^{2n+1} + 11^{n+2}$ chia hết cho $133$ với $n \in \mathbb{N}$.

**Lời giải.**

a) Ta có:

$$A = (2018^{2024} - 1984^{2024}) + (2032^{2024} - 1964^{2024}).$$

Mà $(2018^{2024} - 1984^{2024}) \mathrel{\vdots} (2018 - 1984) = 34$ và $34 \mathrel{\vdots} 17 \Rightarrow (2018^{2024} - 1984^{2024}) \mathrel{\vdots} 17$;

$(2032^{2024} - 1964^{2024}) \mathrel{\vdots} (2032 - 1964) = 68$ và $68 = 17 \cdot 4 \mathrel{\vdots} 17 \Rightarrow (2032^{2024} - 1964^{2024}) \mathrel{\vdots} 17$.

Từ đó suy ra $A \mathrel{\vdots} 17$ (1). Mặt khác,

$$A = (2018^{2024} - 2^{2024}) + (2032^{2024} - 1) - (1964^{2024} - 2^{2024}) - (1984^{2024} - 1).$$

Ta có: $(2018^{2024} - 2^{2024}) \mathrel{\vdots} (2018 - 2) = 2016 \mathrel{\vdots} 3$;

$(1964^{2024} - 2^{2024}) \mathrel{\vdots} (1964 - 2) = 1962 \mathrel{\vdots} 3$;

$(2032^{2024} - 1) \mathrel{\vdots} (2032 - 1) = 2031 \mathrel{\vdots} 3$;

$(1984^{2024} - 1) \mathrel{\vdots} (1984 - 1) = 1983 \mathrel{\vdots} 3$.

Từ đó suy ra $A \mathrel{\vdots} 3$ (2). Từ (1), (2) và kết hợp với $(3; 17) = 1$ suy ra $A \mathrel{\vdots} 51$.

b) Ta có: $B = 7 \cdot 5^{2n} + 12 \cdot 6^n = 7(5^{2n} - 6^n) + 19 \cdot 6^n$.

Mà $5^{2n} - 6^n = (5^2)^n - 6^n = (25^n - 6^n) \mathrel{\vdots} (25 - 6) = 19$ và $19 \cdot 6^n \mathrel{\vdots} 19$, vậy $(7 \cdot 5^{2n} + 12 \cdot 6^n) \mathrel{\vdots} 19$ hay $B \mathrel{\vdots} 19$ với $n \in \mathbb{N}$.

c) Ta có:

$$C = 12^{2n+1} + 11^{n+2} = 12 \cdot 12^{2n} + 121 \cdot 11^n = 12(12^{2n} - 11^n) + 133 \cdot 11^n.$$

Mà $12^{2n} - 11^n = (144^n - 11^n) \mathrel{\vdots} (144 - 11) = 133$ và $133 \cdot 11^n \mathrel{\vdots} 133$, từ đó suy ra $(12^{2n+1} + 11^{n+2}) \mathrel{\vdots} 133$ hay $C \mathrel{\vdots} 133$ với $n \in \mathbb{N}$.

**Bài toán 9.** *Chứng minh rằng với mọi số tự nhiên $n$ ta có:*

a) $2^{2^{2n+1}} + 3$ chia hết cho $7$.

b) $3^{2^{4n+1}} + 2$ chia hết cho $11$.

**Lời giải.**

a) *Phân tích:* Ta thấy $(2^3 - 1) \mathrel{\vdots} 7$ nên ta nghĩ đến tìm số dư khi chia $2^{2n+1}$ cho $3$, từ đó ta có lời giải như sau:

Ta có: $2^{2n+1} = 2 \cdot 2^{2n} = 2(2^{2n} - 1) + 2 = 2(4^n - 1) + 2$, mà $(4^n - 1) \mathrel{\vdots} (4 - 1) = 3$, do đó $2^{2n+1}$ chia cho $3$ dư $2$ nên $2^{2n+1} = 3k + 2$ ($k \in \mathbb{N}$).

$$\Rightarrow 2^{2^{2n+1}} + 3 = 2^{3k+2} + 3 = 2^2 \cdot 2^{3k} + 3 = 2^2(2^{3k} - 1) + 7.$$

Vì $(2^{3k} - 1) \mathrel{\vdots} (2^3 - 1) = 7$ nên $\left[2^2(2^{3k} - 1) + 7\right] \mathrel{\vdots} 7$ hay $(2^{2^{2n+1}} + 3) \mathrel{\vdots} 7$ với mọi số tự nhiên $n$.

b) *Phân tích:* Ta thấy $3^5 - 1 = 242 = 11 \cdot 22 \mathrel{\vdots} 11$ nên ta nghĩ đến tìm số dư khi chia $2^{4n+1}$ cho $5$, từ đó ta có lời giải như sau:

Ta có $2^{4n+1} = 2 \cdot 2^{4n} = 2(2^{4n} - 1) + 2$, mà $(2^{4n} - 1) \mathrel{\vdots} (2^4 - 1) = 15$ và $15 \mathrel{\vdots} 5$ nên $(2^{4n} - 1) \mathrel{\vdots} 5$. Do đó $2^{4n+1}$ chia cho $5$ dư $2$ nên $2^{4n+1} = 5k + 2$ ($k \in \mathbb{N}$).

$$\Rightarrow 3^{2^{4n+1}} + 2 = 3^{5k+2} + 2 = 3^2(3^{5k} - 1) + 11.$$

Vì $(3^{5k} - 1) \mathrel{\vdots} (3^5 - 1) = 242$ và $242 = 11 \cdot 22 \mathrel{\vdots} 11$ nên $(3^{5k} - 1) \mathrel{\vdots} 11$. Từ đó suy ra $3^{2^{4n+1}} + 2$ chia hết cho $11$ với mọi số tự nhiên $n$.

**Bài toán 10.** *Tìm số tự nhiên $n$ sao cho:*

a) $2^{2n} + 2^n + 1$ chia hết cho $7$;

b) $2 \cdot 3^n + 3$ chia hết cho $11$.

**Lời giải.**

a) Với mọi $k \in \mathbb{N}$ thì ta có:

$$\left[(2^3)^{2k} - 1\right] \mathrel{\vdots} (2^3 - 1) = 7 \quad \text{và} \quad \left[(2^3)^k - 1\right] \mathrel{\vdots} (2^3 - 1) = 7.$$

Do đó $(2^{6k} - 1) \mathrel{\vdots} 7$ và $(2^{3k} - 1) \mathrel{\vdots} 7$. Ta xét các trường hợp sau:

- TH1: $n = 3k$ ($k \in \mathbb{N}$), ta có: $2^{2n} + 2^n + 1 = 2^{6k} + 2^{3k} + 1 = (2^{6k} - 1) + (2^{3k} - 1) + 3$ chia cho $7$ dư $3$.
- TH2: $n = 3k + 1$ ($k \in \mathbb{N}$), ta có: $2^{2n} + 2^n + 1 = 2^{6k+2} + 2^{3k+1} + 1 = 2^2(2^{6k} - 1) + 2(2^{3k} - 1) + 7$ chia hết cho $7$.
- TH3: $n = 3k + 2$ ($k \in \mathbb{N}$), ta có: $2^{2n} + 2^n + 1 = 2^{6k+4} + 2^{3k+2} + 1 = 2^4(2^{6k} - 1) + 2^2(2^{3k} - 1) + 21$ chia hết cho $7$.

Vậy $2^{2n} + 2^n + 1$ chia hết cho $7$ khi $n$ không chia hết cho $3$.

b) Với mọi $k \in \mathbb{N}$ thì ta có: $\left[(3^5)^k - 1\right] \mathrel{\vdots} (3^5 - 1) = 242$, mà $242 = 11 \cdot 22 \mathrel{\vdots} 11$ nên $\left[(3^5)^k - 1\right] \mathrel{\vdots} 11$. Ta xét các trường hợp sau:

- TH1: $n = 5k$ ($k \in \mathbb{N}$), ta có $2 \cdot 3^n + 3 = 2\left[(3^5)^k - 1\right] + 5$ chia cho $11$ dư $5$.
- TH2: $n = 5k + 1$ ($k \in \mathbb{N}$), ta có $2 \cdot 3^n + 3 = 2 \cdot 3^{5k+1} + 3 = 6 \cdot 3^{5k} + 3 = 6\left[(3^5)^k - 1\right] + 9$ chia cho $11$ dư $9$.
- TH3: $n = 5k + 2$ ($k \in \mathbb{N}$), ta có $2 \cdot 3^n + 3 = 2 \cdot 3^{5k+2} + 3 = 18 \cdot 3^{5k} + 3 = 18\left[(3^5)^k - 1\right] + 21$ chia cho $11$ dư $10$.
- TH4: $n = 5k + 3$ ($k \in \mathbb{N}$), ta có $2 \cdot 3^n + 3 = 2 \cdot 3^{5k+3} + 3 = 54 \cdot 3^{5k} + 3 = 54\left[(3^5)^k - 1\right] + 57$ chia cho $11$ dư $2$.
- TH5: $n = 5k + 4$ ($k \in \mathbb{N}$), ta có $2 \cdot 3^n + 3 = 2 \cdot 3^{5k+4} + 3 = 162 \cdot 3^{5k} + 3 = 162\left[(3^5)^k - 1\right] + 165$ chia hết cho $11$ (vì $165 = 11 \cdot 15 \mathrel{\vdots} 11$).

Vậy $2 \cdot 3^n + 3$ chia hết cho $11$ khi $n = 5k + 4$ ($k \in \mathbb{N}$).
