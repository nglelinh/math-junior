---
layout: post
title: "Thứ tự thực hiện phép tính"
chapter: '01'
order: 3
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Quy ước thứ tự tính luỹ thừa, nhân chia, cộng trừ và xử lí ba tầng dấu ngoặc."
---

Trên bảng ghi biểu thức $2 + 3 \cdot 4$. Nếu cộng trước rồi nhân ta được $5 \cdot 4 = 20$; nếu nhân trước rồi cộng ta được $2 + 12 = 14$. Để mọi người cùng một biểu thức chỉ ra **duy nhất một đáp số**, toán học đặt ra quy ước thứ tự ưu tiên rõ ràng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững thứ tự thực hiện phép tính đối với biểu thức không có ngoặc và có ngoặc;
- tính đúng giá trị biểu thức chứa cả luỹ thừa và ba loại dấu ngoặc $(~), [~], \{~\}$;
- giải bài toán tìm $x$ bằng cách làm ngược thứ tự phép tính.

</div>

## Quy tắc thứ tự phép tính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Thứ tự ưu tiên).**

1. **Biểu thức không có dấu ngoặc:**
   - Nếu chỉ có cộng, trừ hoặc chỉ có nhân, chia: tính từ **trái sang phải**.
   - Nếu có nhiều phép tính: **Luỹ thừa $\rightarrow$ Nhân và chia $\rightarrow$ Cộng và trừ**.
2. **Biểu thức có dấu ngoặc:** Tính trong ngoặc trước theo thứ tự từ trong ra ngoài:
   $$(~) \rightarrow [~] \rightarrow \{~\}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính giá trị biểu thức:

$$A = 2 \cdot 3^2 - 24 : (6 - 2) = 2 \cdot 9 - 24 : 4 = 18 - 6 = 12.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biểu thức có ba tầng ngoặc).**

$$B = 100 : \{2 \cdot [52 - (35 - 8)]\} = 100 : \{2 \cdot [52 - 27]\} = 100 : \{2 \cdot 25\} = 100 : 50 = 2.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.** Với phép chia và phép nhân đứng cạnh nhau như $18 : 3 \cdot 2$, ta tính từ **trái sang phải**: $(18 : 3) \cdot 2 = 6 \cdot 2 = 12$, không phải $18 : 6 = 3$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $5^2 - 3 \cdot 4 + 8 : 2$.

<details>
<summary>Đáp án</summary>

$5^2 - 3 \cdot 4 + 8 : 2 = 25 - 12 + 4 = 13 + 4 = 17$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số tự nhiên $x$ biết: $3 \cdot (x + 5) - 2^3 = 19$.

<details>
<summary>Đáp án</summary>

$$3 \cdot (x + 5) - 8 = 19 \implies 3 \cdot (x + 5) = 27 \implies x + 5 = 9 \implies x = 4.$$

</details>

**Bài tập 3 (Vận dụng).** Bạn An mua $3$ quyển vở giá $8\,000$ đồng/quyển và $2$ chiếc bút giá $5\,000$ đồng/chiếc. An đưa tờ $50\,000$ đồng. Viết một biểu thức tính số tiền thừa và tính kết quả.

<details>
<summary>Đáp án</summary>

Số tiền thừa là: $50\,000 - (3 \cdot 8\,000 + 2 \cdot 5\,000) = 50\,000 - (24\,000 + 10\,000) = 16\,000$ (đồng).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Không ngoặc: Luỹ thừa $\rightarrow$ Nhân, chia (trái sang phải) $\rightarrow$ Cộng, trừ (trái sang phải).
- Có ngoặc: $(~) \rightarrow [~] \rightarrow \{~\}$.
</div>
