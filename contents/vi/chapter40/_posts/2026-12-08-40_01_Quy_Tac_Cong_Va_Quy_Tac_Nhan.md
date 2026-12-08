---
layout: post
title: "Quy tắc cộng và quy tắc nhân"
chapter: '40'
order: 1
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Phân biệt quy tắc cộng (các phương án loại trừ nhau) và quy tắc nhân (các công đoạn nối tiếp nhau) cùng sơ đồ hình cây."
---

Một thực đơn có $3$ món phở và $4$ món bún: nếu chỉ chọn **một** món để ăn sáng, bạn có $3 + 4 = 7$ lựa chọn (**quy tắc cộng**). Nhưng nếu chọn **một** món ăn sáng và **một** loại nước uống trong $2$ loại trà/cà phê, bạn ghép được $7 \times 2 = 14$ cặp bữa sáng (**quy tắc nhân**). Phân biệt đúng **"hoặc" (cộng)** với **"và / liên tiếp" (nhân)** là nền tảng của mọi bài toán đếm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và áp dụng chính xác **quy tắc cộng** và **quy tắc nhân**;
- vẽ **sơ đồ hình cây** để liệt kê và kiểm tra các bài toán đếm nhiều bước;
- phối hợp cả quy tắc cộng và quy tắc nhân trong bài toán chia trường hợp.

</div>

## Quy tắc cộng và quy tắc nhân

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Quy tắc cộng).** Nếu một công việc có thể thực hiện theo phương án $A$ (có $m$ cách) **hoặc** phương án $B$ (có $n$ cách, không trùng với phương án $A$), thì có **$m + n$** cách thực hiện công việc đó.
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Quy tắc nhân).** Nếu một công việc gồm hai công đoạn **liên tiếp**: công đoạn $1$ có $m$ cách, và với mỗi cách đó công đoạn $2$ có $n$ cách, thì có **$m \cdot n$** cách hoàn thành công việc.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Từ các chữ số $\{1; 2; 3; 4; 5\}$, lập được bao nhiêu số tự nhiên có $3$ chữ số đôi một khác nhau và là số chẵn?

- Chọn chữ số hàng đơn vị (phải chẵn, nên ưu tiên chọn trước!): có **$2$ cách** ($2$ hoặc $4$).
- Chọn chữ số hàng trăm (khác chữ số hàng đơn vị vừa chọn): còn **$4$ cách**.
- Chọn chữ số hàng chục (khác hai chữ số đã chọn): còn **$3$ cách**.
Theo quy tắc nhân, lập được: $2 \cdot 4 \cdot 3 = 24$ số.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Một lớp có $18$ nam và $22$ nữ. Có bao nhiêu cách chọn $1$ bạn làm lớp trưởng? Có bao nhiêu cách chọn $1$ đôi song ca gồm $1$ nam và $1$ nữ?

<details>
<summary>Đáp án</summary>

- Chọn $1$ bạn (nam hoặc nữ, quy tắc cộng): $18 + 22 = 40$ cách.
- Chọn $1$ nam và $1$ nữ (quy tắc nhân): $18 \cdot 22 = 396$ cách.

</details>

**Bài tập 2 (Thông hiểu).** Từ thành phố A đến B có $3$ con đường, từ B đến C có $4$ con đường. Có bao nhiêu cách đi từ A đến C qua B rồi quay về A mà không đi lại con đường nào đã đi?

<details>
<summary>Đáp án</summary>

- Lượt đi A $\to$ B $\to$ C: $3 \cdot 4 = 12$ cách.
- Lượt về C $\to$ B $\to$ A (bỏ $2$ con đường đã đi): $3 \cdot 2 = 6$ cách.
Tổng số cách: $12 \cdot 6 = 72$ cách.

</details>

**Bài tập 3 (Vận dụng).** Có bao nhiêu số tự nhiên gồm $3$ chữ số đôi một khác nhau lập từ $\{0; 1; 2; 3; 4\}$?

<details>
<summary>Đáp án</summary>

- Chữ số hàng trăm khác $0$: có $4$ cách ($1, 2, 3$ hoặc $4$).
- Chữ số hàng chục (khác hàng trăm, có thể lấy $0$): còn $4$ cách.
- Chữ số hàng đơn vị: còn $3$ cách.
Tổng cộng: $4 \cdot 4 \cdot 3 = 48$ số.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chia trường hợp** (xong việc rồi mới xét trường hợp khác) $\to$ **Cộng**.
- **Chia công đoạn** (làm bước 1 rồi mới làm tiếp bước 2) $\to$ **Nhân**.
- Gặp điều kiện ràng buộc (như chữ số đầu $\neq 0$, số chẵn, số lẻ), **ưu tiên chọn vị trí có điều kiện trước**!
</div>
