---
layout: post
title: "Chia hết và dấu hiệu chia hết"
chapter: '01'
order: 4
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Quan hệ chia hết, ước và bội, tính chất chia hết của một tổng và dấu hiệu chia hết cho 2, 5, 3, 9."
---

Lớp 6A có $36$ học sinh. Cô giáo muốn chia đều lớp thành các nhóm có $4$ bạn thì có vừa khít không? Còn chia thành các nhóm $5$ bạn thì sao? Nhìn nhanh chữ số tận cùng hay tổng các chữ số sẽ giúp bạn trả lời ngay mà không cần đặt phép chia.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết quan hệ chia hết, tìm ước và bội của một số tự nhiên;
- áp dụng tính chất chia hết của một tổng hoặc một hiệu;
- nhận biết nhanh các số chia hết cho $2, 5, 3, 9$.

</div>

## Quan hệ chia hết, ước và bội

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chia hết, ước và bội).** Cho $a, b \in \mathbb{N}$ ($b \ne 0$). Nếu có số tự nhiên $q$ sao cho $a = b \cdot q$ thì ta nói $a$ *chia hết* cho $b$, kí hiệu $a \;\vdots\; b$. Khi đó:

- $a$ gọi là *bội* của $b$;
- $b$ gọi là *ước* của $a$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Chia hết của một tổng).** Cho $a, b, m \in \mathbb{N}$ ($m \ne 0$).

- Nếu $a \;\vdots\; m$ và $b \;\vdots\; m$ thì $(a + b) \;\vdots\; m$ (và $(a - b) \;\vdots\; m$ khi $a \ge b$).
- Nếu chỉ có đúng một số hạng không chia hết cho $m$ còn số kia chia hết cho $m$ thì tổng (hoặc hiệu) **không chia hết** cho $m$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Không cần tính tổng, xét xem $A = 24 + 45 + 12$ có chia hết cho $3$ không?

Vì $24 \;\vdots\; 3$, $45 \;\vdots\; 3$ và $12 \;\vdots\; 3$ nên $A \;\vdots\; 3$.
</div>

## Dấu hiệu chia hết cho $2, 5, 3, 9$

| Chia hết cho | Dấu hiệu nhận biết | Ví dụ |
|---|---|---|
| $2$ | Chữ số tận cùng là số chẵn ($0, 2, 4, 6, 8$) | $134, 2020$ |
| $5$ | Chữ số tận cùng là $0$ hoặc $5$ | $75, 190$ |
| $3$ | Tổng các chữ số chia hết cho $3$ | $126$ ($1+2+6=9 \;\vdots\; 3$) |
| $9$ | Tổng các chữ số chia hết cho $9$ | $729$ ($7+2+9=18 \;\vdots\; 9$) |

<div class="content-box insight-box textbook-block" markdown="1">
**Vì sao chỉ cần cộng các chữ số?** Vì $10 = 9 + 1$, $100 = 99 + 1$, nên $\overline{abc} = a(99+1) + b(9+1) + c = (99a + 9b) + (a + b + c)$. Phần $(99a + 9b)$ luôn chia hết cho $9$ (và cho $3$), nên phần dư chỉ phụ thuộc vào tổng chữ số $a + b + c$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm chữ số $*$ để số $\overline{43*}$ chia hết cho cả $2$ và $9$.

- Để chia hết cho $2$, $*$ phải thuộc $\{0; 2; 4; 6; 8\}$.
- Để chia hết cho $9$, tổng chữ số $4 + 3 + * = 7 + *$ phải chia hết cho $9$. Thử lần lượt thấy $* = 2$ (khi đó $7 + 2 = 9 \;\vdots\; 9$). Vậy số cần tìm là $432$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm tập hợp các ước của $18$.

<details>
<summary>Đáp án</summary>

$\text{Ư}(18) = \{1; 2; 3; 6; 9; 18\}$.

</details>

**Bài tập 2 (Thông hiểu).** Trong các số $125, 234, 450, 711$, số nào chia hết cho cả $2, 3, 5$ và $9$?

<details>
<summary>Đáp án</summary>

Số chia hết cho cả $2$ và $5$ phải tận cùng là $0$, chỉ có $450$. Kiểm tra tổng chữ số $4 + 5 + 0 = 9 \;\vdots\; 9$, nên $450$ chia hết cho cả $2, 3, 5, 9$.

</details>

**Bài tập 3 (Vận dụng).** Chứng tỏ rằng tổng của ba số tự nhiên liên tiếp luôn chia hết cho $3$.

<details>
<summary>Đáp án</summary>

Gọi ba số tự nhiên liên tiếp là $n$, $n + 1$, $n + 2$ ($n \in \mathbb{N}$). Tổng của chúng là:

$$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1) \;\vdots\; 3.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chia hết cho $2$ và $5$ xét chữ số tận cùng; chia hết cho $3$ và $9$ xét tổng các chữ số.
- Mọi số chia hết cho $9$ đều chia hết cho $3$, nhưng điều ngược lại không chắc đúng (ví dụ $12 \;\vdots\; 3$ nhưng $12 \not\vdots\; 9$).
</div>
