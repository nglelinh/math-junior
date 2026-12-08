---
layout: post
title: "Phép tính với phân số"
chapter: '03'
order: 3
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Cộng, trừ, nhân, chia phân số qua hình ảnh thanh chia đều và hai bài toán cơ bản về phân số."
---

Mẹ mua một chiếc bánh pizza cắt thành $2$ phần bằng nhau và một chiếc bánh khác giống hệt nhưng cắt thành $3$ phần bằng nhau. Bạn ăn $1$ miếng ở bánh thứ nhất ($\tfrac{1}{2}$ chiếc) và em ăn $1$ miếng ở bánh thứ hai ($\tfrac{1}{3}$ chiếc). Tổng cộng hai anh em đã ăn bao nhiêu phần của một chiếc bánh?

Rõ ràng ta **không thể** cộng thẳng $1 + 1 = 2$ rồi chia $2 + 3 = 5$, vì hai miếng bánh có kích thước khác nhau. Để cộng hoặc trừ được, ta phải chia lại cả hai chiếc bánh thành các phần **cùng kích thước**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo cộng, trừ, nhân, chia phân số;
- vận dụng tính chất giao hoán, kết hợp, phân phối để tính hợp lí;
- giải hai bài toán cơ bản về phân số trong đời sống (tìm giá trị phân số của một số và tìm một số biết giá trị phân số của nó).

</div>

## Cộng và trừ phân số

Khi hai phân số có cùng mẫu dương, một phần ở phân số này có đúng kích thước bằng một phần ở phân số kia. Nếu khác mẫu, ta **quy đồng mẫu số** trước khi cộng hoặc trừ.

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Cộng, trừ hai phân số).**

1. **Cùng mẫu:** $\dfrac{a}{m} + \dfrac{b}{m} = \dfrac{a + b}{m}$ và $\dfrac{a}{m} - \dfrac{b}{m} = \dfrac{a - b}{m}$ (với $m \ne 0$).
2. **Khác mẫu:** Quy đồng về cùng mẫu dương chung $m$, rồi cộng hoặc trừ các tử và giữ nguyên mẫu chung.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\dfrac{1}{2} + \dfrac{1}{3}$ và $\dfrac{5}{6} - \dfrac{1}{4}$.

- Với $\dfrac{1}{2} + \dfrac{1}{3}$: chọn mẫu chung $\operatorname{BCNN}(2, 3) = 6$. Ta có:
  $$\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}.$$
- Với $\dfrac{5}{6} - \dfrac{1}{4}$: chọn mẫu chung $\operatorname{BCNN}(6, 4) = 12$. Ta có:
  $$\dfrac{5}{6} - \dfrac{1}{4} = \dfrac{10}{12} - \dfrac{3}{12} = \dfrac{7}{12}.$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi nhớ (Tính chất phép cộng).** Phép cộng phân số có tính chất giao hoán, kết hợp và cộng với $0$. Nhờ đó ta có thể nhóm các phân số cùng mẫu hoặc có tổng bằng $1$ để tính nhanh.
</div>

## Minh hoạ: Thanh phân số và quy đồng

Chọn hai phân số ở trên, rồi bấm **Quy đồng mẫu chung** để thấy hai thanh được chia lại thành các ô bằng nhau trước khi ghép vào thanh tổng:

{% include interactive-frame.html path="interactives/chapter03/fraction-bar.html" title="Minh hoạ: Cộng hai phân số bằng thanh chia" description="Chọn tử và mẫu của hai phân số rồi bấm Quy đồng mẫu chung để quan sát." height="390px" %}

## Nhân và chia phân số

Nếu phép cộng là "ghép các phần cùng kích thước", thì phép nhân $\dfrac{a}{b} \cdot \dfrac{c}{d}$ trả lời câu hỏi: *lấy $\dfrac{a}{b}$ của một phần $\dfrac{c}{d}$ thì được bao nhiêu?*

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Nhân và chia hai phân số).**

- **Phép nhân:** $\dfrac{a}{b} \cdot \dfrac{c}{d} = \dfrac{a \cdot c}{b \cdot d}$ (với $b, d \ne 0$).
- **Phân số nghịch đảo:** Hai số gọi là *nghịch đảo* của nhau nếu tích của chúng bằng $1$. Số nghịch đảo của $\dfrac{c}{d}$ (với $c, d \ne 0$) là $\dfrac{d}{c}$.
- **Phép chia:** $\dfrac{a}{b} : \dfrac{c}{d} = \dfrac{a}{b} \cdot \dfrac{d}{c} = \dfrac{a \cdot d}{b \cdot c}$ (với $b, c, d \ne 0$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính hợp lí:

$$A = \dfrac{3}{7} \cdot \dfrac{5}{11} + \dfrac{3}{7} \cdot \dfrac{6}{11}.$$

Áp dụng tính chất phân phối của phép nhân đối với phép cộng:

$$A = \dfrac{3}{7} \cdot \left(\dfrac{5}{11} + \dfrac{6}{11}\right) = \dfrac{3}{7} \cdot 1 = \dfrac{3}{7}.$$
</div>

## Hai bài toán cơ bản về phân số

<div class="textbook-statement" markdown="1">
**Quy tắc 3 (Hai bài toán về phân số).**

1. **Tìm giá trị phân số của một số cho trước:** Muốn tìm $\dfrac{m}{n}$ của số $a$, ta tính $a \cdot \dfrac{m}{n}$.
2. **Tìm một số biết giá trị phân số của nó:** Muốn tìm một số biết $\dfrac{m}{n}$ của nó bằng $b$ ($m, n \ne 0$), ta tính $b : \dfrac{m}{n}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tiền sách và quãng đường).**

1. Một cuốn sách giá $60\,000$ đồng đang giảm $\dfrac{1}{4}$ giá bìa. Số tiền được giảm là $60\,000 \cdot \dfrac{1}{4} = 15\,000$ đồng, nên giá bán còn $45\,000$ đồng.
2. Bạn Minh đi bộ được $600\text{ m}$, chiếm $\dfrac{3}{5}$ quãng đường từ nhà tới trường. Độ dài cả quãng đường là:
   $$600 : \dfrac{3}{5} = 600 \cdot \dfrac{5}{3} = 1000\text{ m} = 1\text{ km}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $\dfrac{2}{5} + \dfrac{3}{10}$ và $\dfrac{4}{9} : \dfrac{2}{3}$.

<details>
<summary>Đáp án</summary>

- $\dfrac{2}{5} + \dfrac{3}{10} = \dfrac{4}{10} + \dfrac{3}{10} = \dfrac{7}{10}$.
- $\dfrac{4}{9} : \dfrac{2}{3} = \dfrac{4}{9} \cdot \dfrac{3}{2} = \dfrac{12}{18} = \dfrac{2}{3}$.

</details>

**Bài tập 2 (Thông hiểu).** Tính hợp lí giá trị biểu thức:

$$B = \dfrac{-5}{9} \cdot \dfrac{4}{13} + \dfrac{-5}{9} \cdot \dfrac{9}{13} + \dfrac{5}{9}.$$

<details>
<summary>Đáp án</summary>

$$B = \dfrac{-5}{9} \cdot \left(\dfrac{4}{13} + \dfrac{9}{13}\right) + \dfrac{5}{9} = \dfrac{-5}{9} \cdot 1 + \dfrac{5}{9} = 0.$$

</details>

**Bài tập 3 (Vận dụng).** Một bể nước đang chứa $1200$ lít nước, chiếm $\dfrac{3}{4}$ dung tích của bể. Cần bơm thêm bao nhiêu lít nước nữa thì đầy bể?

<details>
<summary>Đáp án</summary>

Dung tích toàn phần của bể là: $1200 : \dfrac{3}{4} = 1600$ (lít).
Lượng nước cần bơm thêm để đầy bể là: $1600 - 1200 = 400$ (lít).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cộng, trừ phân số khác mẫu phải quy đồng mẫu dương chung trước rồi mới cộng, trừ tử số.
- Nhân phân số lấy tử nhân tử, mẫu nhân mẫu; chia phân số là nhân với phân số nghịch đảo.
- Muốn tìm $\dfrac{m}{n}$ của $a$ ta nhân $a$ với $\dfrac{m}{n}$; muốn tìm một số khi biết $\dfrac{m}{n}$ của nó bằng $b$ ta chia $b$ cho $\dfrac{m}{n}$.
</div>
