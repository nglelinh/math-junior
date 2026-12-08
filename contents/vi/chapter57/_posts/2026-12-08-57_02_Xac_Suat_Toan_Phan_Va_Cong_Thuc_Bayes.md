---
layout: post
title: "Công thức xác suất toàn phần và công thức Bayes"
chapter: '57'
order: 2
lang: vi
categories:
- chapter57
lesson_type: required
excerpt: "Công thức xác suất toàn phần và công thức Bayes để cập nhật xác suất nguyên nhân khi đã biết kết quả quan sát trong y khoa và kĩ thuật."
---

Một xét nghiệm y tế báo kết quả **dương tính**. Liệu người đó có chắc chắn mắc bệnh không? Câu trả lời thường làm nhiều người bất ngờ nếu bệnh đó hiếm gặp! Để đảo ngược chiều suy luận từ **kết quả** về **nguyên nhân**, ta sử dụng **công thức xác suất toàn phần** và **công thức Bayes**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và áp dụng **công thức xác suất toàn phần** cho hệ đầy đủ hai biến cố $B$ và $\overline{B}$;
- phát biểu và vận dụng **công thức Bayes** để tính xác suất hậu nghiệm $P(B \mid A)$;
- giải quyết bài toán thực tế về xét nghiệm y khoa, lọc thư rác, kiểm định chất lượng sản phẩm.

</div>

## Công thức xác suất toàn phần

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức xác suất toàn phần).** Cho hai biến cố $A$ và $B$ với $0 < P(B) < 1$. Khi đó:
$$P(A) = P(B)\cdot P(A \mid B) + P(\overline{B})\cdot P(A \mid \overline{B}).$$
</div>

Ý nghĩa rất tự nhiên: biến cố $A$ có thể xảy ra qua hai con đường rời nhau — hoặc cùng $B$, hoặc cùng $\overline{B}$ — nên tổng xác suất bằng tổng xác suất của hai nhánh trên sơ đồ cây.

## Công thức Bayes

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Công thức Bayes).** Với $0 < P(B) < 1$ và $P(A) > 0$, ta có:
$$P(B \mid A) = \frac{P(B)\cdot P(A \mid B)}{P(A)} = \frac{P(B)\cdot P(A \mid B)}{P(B)\cdot P(A \mid B) + P(\overline{B})\cdot P(A \mid \overline{B})}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một nhà máy có hai dây chuyền I và II. Dây chuyền I sản xuất $60\%$ sản lượng với tỉ lệ phế phẩm $2\%$; dây chuyền II sản xuất $40\%$ sản lượng với tỉ lệ phế phẩm $5\%$. Lấy ngẫu nhiên $1$ sản phẩm.
1. Tính xác suất sản phẩm đó là phế phẩm.
2. Biết sản phẩm lấy ra là phế phẩm, tính xác suất nó do dây chuyền I sản xuất.

**Lời giải.**
Gọi $B$: "sản phẩm từ dây chuyền I" ($P(B) = 0{,}6; P(\overline{B}) = 0{,}4$) và $A$: "sản phẩm là phế phẩm" ($P(A \mid B) = 0{,}02; P(A \mid \overline{B}) = 0{,}05$).
1. Theo công thức xác suất toàn phần:
   $$P(A) = 0{,}6\cdot 0{,}02 + 0{,}4\cdot 0{,}05 = 0{,}012 + 0{,}020 = 0{,}032.$$
2. Theo công thức Bayes:
   $$P(B \mid A) = \frac{0{,}6\cdot 0{,}02}{0{,}032} = \frac{0{,}012}{0{,}032} = 0{,}375 = 37{,}5\%.$$
</div>

## Minh hoạ: Bảng tần số Bayes $300$ người trong xét nghiệm y khoa

Hãy kéo các thanh trượt độ nhạy (True Positive), dương tính giả (False Positive) và tỉ lệ mắc bệnh nền để thấy trực quan vì sao khi bệnh rất hiếm, phần lớn ca dương tính vẫn có thể là **âm tính thật**:

{% include interactive-frame.html path="interactives/chapter57/bayes-tree.html" title="Minh hoạ: Công thức Bayes với 300 người" description="Thay đổi độ nhạy, dương tính giả và tỉ lệ bệnh nền để tính xác suất mắc bệnh thực sự khi dương tính." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $P(B) = 0{,}3$, $P(A \mid B) = 0{,}8$ và $P(A \mid \overline{B}) = 0{,}2$. Tính $P(A)$.

<details>
<summary>Đáp án</summary>

$P(A) = 0{,}3\cdot 0{,}8 + 0{,}7\cdot 0{,}2 = 0{,}24 + 0{,}14 = 0{,}38$.

</details>

**Bài tập 2 (Thông hiểu).** Tiếp tục dữ kiện Bài tập 1, tính $P(B \mid A)$ (làm tròn đến hàng phần nghìn).

<details>
<summary>Đáp án</summary>

$P(B \mid A) = \frac{0{,}3\cdot 0{,}8}{0{,}38} = \frac{0{,}24}{0{,}38} = \frac{12}{19} \approx 0{,}632$.

</details>

**Bài tập 3 (Vận dụng).** Một căn bệnh hiếm gặp có tỉ lệ mắc trong cộng đồng là $1\%$. Bộ xét nghiệm có độ nhạy $95\%$ (nếu mắc bệnh thì $95\%$ ra dương tính) và tỉ lệ dương tính giả là $4\%$ (nếu không mắc bệnh vẫn có $4\%$ ra dương tính). Một người có kết quả dương tính; tính xác suất người đó thực sự mắc bệnh.

<details>
<summary>Đáp án</summary>

Đặt $B$: "mắc bệnh" ($P(B) = 0{,}01; P(\overline{B}) = 0{,}99$), $A$: "dương tính".
- $P(A) = 0{,}01\cdot 0{,}95 + 0{,}99\cdot 0{,}04 = 0{,}0095 + 0{,}0396 = 0{,}0491$.
- $P(B \mid A) = \frac{0{,}0095}{0{,}0491} = \frac{95}{491} \approx 19{,}35\%$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Toàn phần: $P(A) = P(B)P(A \mid B) + P(\overline{B})P(A \mid \overline{B})$.
- Bayes: $P(B \mid A) = \frac{P(B)P(A \mid B)}{P(A)}$.
</div>
