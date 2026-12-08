---
layout: post
title: "Công thức cộng và công thức nhân xác suất"
chapter: '51'
order: 2
lang: vi
categories:
- chapter51
lesson_type: required
excerpt: "Quy tắc cộng xác suất cho hai biến cố bất kì hoặc xung khắc, quy tắc nhân cho hai biến cố độc lập và sơ đồ hình cây."
---

Khi biết xác suất thành công của từng thành phần, làm sao tính xác suất hệ thống gồm $2$ động cơ dự phòng hoạt động tốt (chỉ cần **ít nhất $1$** động cơ chạy), hay xác suất cả hai xạ thủ đều bắn trúng? Hai công thức cốt lõi — **công thức cộng** và **công thức nhân** — kết hợp cùng **sơ đồ hình cây** sẽ giải quyết gọn mọi bài toán này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **công thức cộng xác suất** $P(A \cup B) = P(A) + P(B) - P(AB)$ (và $P(A) + P(B)$ khi xung khắc);
- áp dụng **công thức nhân xác suất** $P(AB) = P(A) \cdot P(B)$ khi $A, B$ độc lập;
- vẽ **sơ đồ hình cây** để giải bài toán xác suất nhiều bước.

</div>

## Công thức cộng và công thức nhân

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hai quy tắc tính xác suất).**
1. **Công thức cộng tổng quát:** Với hai biến cố $A, B$ bất kì:
   $$P(A \cup B) = P(A) + P(B) - P(A \cap B).$$
   *(Đặc biệt nếu $A, B$ **xung khắc** thì $P(A \cup B) = P(A) + P(B)$.)*
2. **Công thức nhân cho biến cố độc lập:** Nếu $A$ và $B$ **độc lập** với nhau thì:
   $$P(A \cap B) = P(A) \cdot P(B).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hai người A và B bắn độc lập vào bia với xác suất trúng lần lượt là $0{,}7$ và $0{,}8$. Tính xác suất để:
a) Cả hai người đều bắn trúng;
b) Có ít nhất một người bắn trúng.

**Lời giải.** Gọi $A, B$ là biến cố người A, B bắn trúng ($A, B$ độc lập).
a) $P(AB) = P(A) \cdot P(B) = 0{,}7 \cdot 0{,}8 = 0{,}56$.
b) Dùng công thức cộng: $P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}7 + 0{,}8 - 0{,}56 = 0{,}94$.
   *(Hoặc dùng biến cố đối "cả hai đều trượt": $1 - 0{,}3 \cdot 0{,}2 = 1 - 0{,}06 = 0{,}94$!)*
</div>

## Minh hoạ: Sơ đồ cây xác suất

Hãy kéo hai thanh trượt $P(A)$ và $P(B)$ để quan sát xác suất trên từng nhánh của sơ đồ cây, $P(A \cap B)$ và $P(A \cup B)$ tự động cập nhật:

{% include interactive-frame.html path="interactives/chapter51/probability-tree.html" title="Minh hoạ: Sơ đồ cây xác suất" description="Thay đổi P(A) và P(B) để theo dõi quy tắc nhân và quy tắc cộng xác suất trên sơ đồ cây." height="300px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $P(A) = 0{,}4$, $P(B) = 0{,}5$ và $P(AB) = 0{,}2$. Tính $P(A \cup B)$.

<details>
<summary>Đáp án</summary>

$P(A \cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$.

</details>

**Bài tập 2 (Thông hiểu).** Một máy bay có hai động cơ hoạt động độc lập, xác suất mỗi động cơ bị hỏng trong chuyến bay là $0{,}05$. Máy bay bay an toàn nếu có ít nhất một động cơ không hỏng. Tính xác suất máy bay bay an toàn.

<details>
<summary>Đáp án</summary>

Xác suất cả hai động cơ đều hỏng: $0{,}05 \cdot 0{,}05 = 0{,}0025$.
Xác suất bay an toàn (ít nhất 1 động cơ chạy): $1 - 0{,}0025 = 0{,}9975$ ($99{,}75\%$).

</details>

**Bài tập 3 (Vận dụng).** Trong một lớp học, $60\%$ học sinh thích Toán, $50\%$ thích Văn và $30\%$ thích cả hai môn. Chọn ngẫu nhiên $1$ học sinh. Tính xác suất để học sinh đó không thích cả Toán lẫn Văn.

<details>
<summary>Đáp án</summary>

Xác suất thích ít nhất một trong hai môn: $P(T \cup V) = 0{,}6 + 0{,}5 - 0{,}3 = 0{,}8$.
Xác suất không thích môn nào: $1 - 0{,}8 = 0{,}2$ ($20\%$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cộng tổng quát:** $P(A \cup B) = P(A) + P(B) - P(AB)$ (không trừ phần giao sẽ bị đếm đúp!).
- **Nhân độc lập:** $P(AB) = P(A) \cdot P(B)$.
</div>
