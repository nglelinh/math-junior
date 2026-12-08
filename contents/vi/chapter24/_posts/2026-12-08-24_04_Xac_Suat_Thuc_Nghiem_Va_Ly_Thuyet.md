---
layout: post
title: "Xác suất thực nghiệm và xác suất lí thuyết"
chapter: '24'
order: 4
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Mối liên hệ giữa xác suất thực nghiệm (khi số lần thử lớn) và xác suất lí thuyết, ứng dụng ước lượng số lượng tổng thể."
---

Nếu một đồng xu cân đối có xác suất lí thuyết ra mặt Ngửa là $0{,}5$, tại sao tung $10$ lần có thể chỉ ra $3$ lần Ngửa ($0{,}3$)? Nhưng nếu tung $10\,000$ lần, tỉ lệ đó gần như chắc chắn nằm rất sát $0{,}5$. Cầu nối giữa lí thuyết và thực nghiệm này chính là quy luật nền tảng của xác suất thống kê: **Luật số lớn**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt **xác suất lí thuyết** $P(E)$ (tính bằng mô hình đếm) và **xác suất thực nghiệm** (tính từ $n$ lần thử);
- hiểu rằng khi số lần thử $n$ càng lớn thì xác suất thực nghiệm càng tiến sát tới xác suất lí thuyết;
- ứng dụng mối liên hệ này để ước lượng xác suất chưa biết hoặc số phần tử trong mẫu lớn.

</div>

## Mối liên hệ giữa hai loại xác suất

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Ổn định khi số lần thử lớn).** Khi thực hiện một phép thử ngẫu nhiên lặp đi lặp lại $n$ lần, nếu $n$ **càng lớn** thì **xác suất thực nghiệm** của biến cố $E$ ($\dfrac{k}{n}$) càng gần với **xác suất lí thuyết** $P(E)$.
</div>

Ứng dụng cực hay trong thực tế: khi **không biết trước** mô hình đồng khả năng (ví dụ: không biết một hạt giống có tỉ lệ nảy mầm là bao nhiêu, hay một hộp kín có bao nhiêu bi đỏ trong $100$ viên bi), người ta làm thí nghiệm đủ nhiều lần rồi lấy xác suất thực nghiệm làm giá trị ước lượng cho xác suất lí thuyết!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một hộp kín đựng $100$ viên bi gồm bi xanh và bi đỏ có kích thước giống nhau. Thực hiện lặp lại $200$ lần việc lấy ngẫu nhiên $1$ viên bi, ghi lại màu rồi trả lại hộp, thấy có $62$ lần lấy được bi đỏ. Hãy ước lượng số viên bi đỏ có trong hộp.

- Xác suất thực nghiệm lấy được bi đỏ: $\dfrac{62}{200} = 0{,}31 = 31\%$.
- Vì số lần thử $n = 200$ khá lớn, ta ước lượng xác suất lí thuyết $P(\text{đỏ}) \approx 0{,}31$.
- Số viên bi đỏ ước lượng trong hộp: $100 \cdot 0{,}31 = 31$ (khoảng $31$ viên bi đỏ).
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter24/experimental-prob.html" title="Minh hoạ: Xác suất thực nghiệm hội tụ về lí thuyết" description="Bấm Tung 100 lần để xem tần suất mặt Ngửa tiến sát vạch lí thuyết 50%." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối $6$ mặt. Xác suất lí thuyết xuất hiện mặt $4$ chấm là bao nhiêu? Nếu gieo $120$ lần, dự kiến mặt $4$ chấm xuất hiện khoảng bao nhiêu lần?

<details>
<summary>Đáp án</summary>

Xác suất lí thuyết: $P = \dfrac{1}{6}$.
Số lần dự kiến trong $120$ lần gieo: $120 \cdot \dfrac{1}{6} = 20$ lần.

</details>

**Bài tập 2 (Thông hiểu).** Một nhà máy kiểm tra ngẫu nhiên $500$ chiếc bóng đèn sản xuất trong ngày và phát hiện $15$ bóng bị lỗi. Hãy ước lượng xác suất một bóng đèn xuất xưởng bị lỗi, và dự đoán trong lô $2\,000$ bóng đèn có khoảng bao nhiêu bóng bị lỗi.

<details>
<summary>Đáp án</summary>

Xác suất thực nghiệm bóng lỗi: $\dfrac{15}{500} = 0{,}03 = 3\%$.
Dự đoán trong $2\,000$ bóng có khoảng: $2\,000 \cdot 0{,}03 = 60$ bóng bị lỗi.

</details>

**Bài tập 3 (Vận dụng).** Bạn An gieo một con xúc xắc không rõ có cân đối hay không $600$ lần và thấy mặt $6$ chấm xuất hiện $250$ lần. Con xúc xắc này có khả năng cân đối không? Vì sao?

<details>
<summary>Đáp án</summary>

Nếu xúc xắc cân đối thì xác suất lí thuyết của mặt $6$ chấm là $\dfrac{1}{6} \approx 16{,}7\%$ (trong $600$ lần chỉ nên ra khoảng $100$ lần).
Thực tế mặt $6$ chấm ra tới $\dfrac{250}{600} \approx 41{,}7\%$ (gấp $2{,}5$ lần mức kì vọng ở cỡ mẫu lớn $600$). Do đó con xúc xắc này **rất có thể không cân đối** (bị lệch trọng tâm).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khi $n$ lớn, xác suất thực nghiệm $\approx$ xác suất lí thuyết $P(E)$.
- Từ xác suất lí thuyết $P(E)$, số lần xảy ra dự kiến trong $N$ phép thử là $N \cdot P(E)$.
- Trong khoá **Xác suất và Thống kê**, tính chất này được phát biểu chặt chẽ thành **Luật số lớn**.
</div>
