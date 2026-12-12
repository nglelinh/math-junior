---
layout: thtt_article
title: "Thi trắc nghiệm dưới góc nhìn xác suất (tiếp theo kì trước)"
slug: "13-thi-trac-nghiem-duoi-goc-nhin-xac-suat"
section: "Toán học & Đời sống"
author: "Đặng Hùng Thắng (ĐHKHTN, ĐHQG Hà Nội)"
issue: 371
month: "05"
year: 2008
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/371/13-thi-trac-nghiem-duoi-goc-nhin-xac-suat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-doisong.webp' | relative_url }}" alt="Chuyên mục Toán học & Đời sống">
</figure>

Một phương pháp giảm xác suất sai lầm, nâng cao độ tin cậy trong thi trắc nghiệm (TN) là trừ điểm các câu sai.

### Bài toán 3

*Giả sử đề thi trắc nghiệm có $10$ câu hỏi, mỗi câu có $4$ đáp án trả lời trong đó chỉ có $1$ đáp án đúng. Mỗi câu đúng được cộng $5$ điểm, mỗi câu sai bị trừ $a$ điểm. Để tránh điểm âm ta quy định điểm ghi trên bài của học sinh là $X = \max\{0, Y\}$, trong đó $Y$ là điểm thực của học sinh. Thí sinh sẽ đỗ nếu đạt ít nhất $25$ điểm. Ứng với mỗi trường hợp $a = 1; 2$, hãy tính:*
a) Tỉ lệ học sinh của nhóm $\Delta$ bị điểm $0$.
b) Điểm trung bình của các học sinh trong nhóm $\Delta$.
c) Tỉ lệ học sinh của nhóm $\Delta$ thi đỗ.

**Lời giải.** Chọn một học sinh bất kì trong nhóm $\Delta$ (giả sử là An). Gọi $T$ là số câu trả lời đúng của An. Từ công thức (1) *(kì trước)*, ta có bảng phân bố xác suất của $T$ *(Bảng 2)*:

| $T$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $P$ | 0,0563 | 0,1877 | 0,2816 | 0,2503 | 0,1460 | 0,0584 | 0,0162 | 0,0031 | 0,0004 | 0,0000 | 0,0000 |

Số điểm thực mà An nhận được là $Y = 5T - a(10 - T) = (5 + a)T - 10a$. Số điểm ghi trên bài là

$$X = \max\{0, Y\} = \max\{0, (5 + a)T - 10a\} \tag{2}$$

#### I. Trường hợp mỗi câu sai trừ 1 điểm ($a = 1$)

Theo (2) ta có $X = \max\{0, 6T - 10\}$ *(Bảng 3)*:

| $T$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $X$ | 0 | 0 | 2 | 8 | 14 | 20 | 26 | 32 | 38 | 44 | 50 |

a) An bị điểm $0$ khi trả lời đúng nhiều nhất $1$ câu:

$$P(X = 0) = P(T = 0) + P(T = 1) = 0{,}0563 + 0{,}1877 = 0{,}244.$$

Vậy tỉ lệ học sinh nhóm $\Delta$ bị điểm $0$ là $24{,}4\%$.

b) Kết hợp bảng 2 và bảng 3 ta có bảng phân bố xác suất của $X$ *(Bảng 4)*:

| $X$ | 0 | 2 | 8 | 14 | 20 | 26 | 32 | 38 | 44 | 50 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $P$ | 0,244 | 0,2816 | 0,2503 | 0,1460 | 0,0584 | 0,0162 | 0,0031 | 0,0004 | 0,0000 | 0,0000 |

Từ bảng 4 tính được $E(X) = 6{,}314$. Vậy điểm trung bình của nhóm $\Delta$ là $6{,}314$ điểm.

c) Xác suất để An thi đỗ là

$$P(X \ge 25) = P(X = 26) + P(X = 32) + P(X = 38) + P(X = 44) + P(X = 50) = 0{,}0197.$$

Vậy tỉ lệ thi đỗ của nhóm $\Delta$ là $1{,}97\%$.

#### II. Trường hợp mỗi câu sai trừ 2 điểm ($a = 2$)

Theo (2) ta có $X = \max\{0, 7T - 20\}$ *(Bảng 5)*:

| $T$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $X$ | 0 | 0 | 0 | 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50 |

a) An bị điểm $0$ khi trả lời đúng nhiều nhất $2$ câu:

$$P(X = 0) = P(T = 0) + P(T = 1) + P(T = 2) = 0{,}0563 + 0{,}1877 + 0{,}2816 = 0{,}5256.$$

Vậy tỉ lệ bị điểm $0$ là $52{,}56\%$.

b) Bảng phân bố xác suất của $X$ *(Bảng 6)*:

| $X$ | 0 | 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $P$ | 0,5256 | 0,2503 | 0,1460 | 0,0584 | 0,0162 | 0,0031 | 0,0004 | 0,0000 | 0,0000 |

Từ bảng 6 tính được $E(X) = 2{,}75$. Điểm trung bình của nhóm $\Delta$ là $2{,}75$ điểm.

c) Xác suất để An thi đỗ:

$$P(X \ge 25) = P(X = 29) + P(X = 36) + P(X = 43) + P(X = 50) = 0{,}0035.$$

Vậy tỉ lệ thi đỗ của nhóm $\Delta$ là $0{,}35\%$. $\square$

**Bảng tổng kết (đề 4 phương án):**

| Kết quả thi của nhóm $\Delta$ | Không trừ điểm câu sai | Mỗi câu sai trừ 1 điểm | Mỗi câu sai trừ 2 điểm |
| --- | :---: | :---: | :---: |
| Tỉ lệ điểm 0 | 5,63% | 24,34% *(24,4%)* | 52,5% |
| Tỉ lệ đỗ nhầm | 7,81% | 1,97% | 0,35% |
| Điểm trung bình | 12,5 | 6,31 | 2,75 |

---

Một cách khác để làm giảm xác suất sai lầm trong thi TN là tăng số phương án lựa chọn trong mỗi câu hỏi (nhiều nước dùng 5 phương án).

### Bài toán 4

*Giả sử đề thi trắc nghiệm có $10$ câu hỏi, mỗi câu có $5$ đáp án trả lời trong đó chỉ có $1$ đáp án đúng. Mỗi câu đúng được $5$ điểm, mỗi câu sai được $0$ điểm. Thí sinh đỗ nếu đạt ít nhất $25$ điểm. Hãy tính:*
a) Tỉ lệ học sinh của nhóm $\Delta$ bị điểm $0$.
b) Điểm trung bình của các học sinh trong nhóm $\Delta$.
c) Tỉ lệ học sinh của nhóm $\Delta$ thi đỗ.

**Lời giải.** Với mỗi câu, xác suất chọn đúng là $0{,}2$ và chọn sai là $0{,}8$.
a) Xác suất để An nhận điểm $0$ là $(0{,}8)^{10} \approx 0{,}1073$. Vậy tỉ lệ bị điểm $0$ là $10{,}73\%$.
b) $P(X = 5k) = C_{10}^k (0{,}2)^k (0{,}8)^{10-k}$. Bảng phân bố xác suất của $X$ *(Bảng 7)*:

| $X$ | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $P$ | 0,107 | 0,268 | 0,302 | 0,201 | 0,088 | 0,026 | 0,006 | 0,0008 | 0,000 | 0,0000 | 0,0000 |

Từ bảng 7 suy ra kì vọng $E(X) \approx 10$. Vậy điểm trung bình của nhóm $\Delta$ là $10$ điểm.

c) Xác suất để An thi đỗ là

$$P(X \ge 25) = P(X = 25) + P(X = 30) + P(X = 35) + P(X = 40) + P(X = 45) + P(X = 50) = 0{,}0328.$$

Vậy tỉ lệ học sinh nhóm $\Delta$ thi đỗ là $3{,}28\%$. $\square$

**Bảng tổng kết (không trừ điểm câu sai):**

| Kết quả thi của nhóm $\Delta$ | Mỗi câu có 4 đáp án | Mỗi câu có 5 đáp án |
| --- | :---: | :---: |
| Tỉ lệ điểm 0 | 5,63% | 10,7% |
| Tỉ lệ đỗ nhầm | 7,81% | 3,28% |
| Điểm trung bình | 12,5 | 10 |

Bây giờ xét phương án thi TN có $10$ câu hỏi, mỗi câu $5$ đáp án, mỗi câu đúng cộng $5$ điểm, mỗi câu sai trừ $a$ điểm ($a \in \{1; 2\}$), điểm ghi trên bài $X = \max\{0, Y\}$, đỗ nếu đạt ít nhất $25$ điểm. Mời các bạn tự phát biểu và giải bài toán tương tự như Bài toán 3 ở trên.
