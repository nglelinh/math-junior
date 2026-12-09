---
layout: post
title: "Giải bài toán bằng cách lập phương trình"
chapter: '18'
order: 2
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Quy trình ba bước lập phương trình bậc nhất một ẩn để giải các bài toán chuyển động, năng suất và tỷ lệ phần trăm."
---

Toán học trở nên hữu ích nhất khi giải quyết những câu hỏi thực tế không viết sẵn công thức $x$: *"Mấy giờ hai xe gặp nhau?"*, *"Mỗi giờ tổ công nhân làm được bao nhiêu sản phẩm?"*. Chìa khoá là đặt một đại lượng chưa biết làm ẩn $x$ rồi dịch các câu chữ thành một phương trình.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững quy trình $3$ bước giải bài toán bằng cách lập phương trình;
- biết chọn ẩn $x$ khéo léo và đặt **điều kiện thích hợp** cho ẩn (nguyên dương, dương, hoặc giới hạn);
- lập và giải phương trình cho bài toán **chuyển động** ($S = v \cdot t$), **năng suất** và **phần trăm**.

</div>

## Quy trình ba bước lập phương trình

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Ba bước giải toán).**
1. **Lập phương trình:** Chọn ẩn số ($x$) và đặt điều kiện thích hợp; biểu diễn các đại lượng chưa biết khác theo $x$; dựa vào sự kiện bằng nhau trong đề để lập phương trình.
2. **Giải phương trình:** Tìm giá trị của $x$.
3. **Kết luận:** Kiểm tra xem nghiệm tìm được có **thoả mãn điều kiện** ban đầu không rồi trả lời câu hỏi của bài toán (kèm đơn vị).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán chuyển động).** Một ô tô đi từ A đến B với vận tốc $50\text{ km/h}$, lúc về đi với vận tốc $40\text{ km/h}$. Biết thời gian về nhiều hơn thời gian đi là $30$ phút ($0{,}5$ giờ). Tính độ dài quãng đường AB.

- Gọi độ dài quãng đường AB là $x$ ($\text{km}$, điều kiện $x > 0$).
- Thời gian lúc đi: $\dfrac{x}{50}$ (giờ); thời gian lúc về: $\dfrac{x}{40}$ (giờ).
- Vì thời gian về nhiều hơn thời gian đi $0{,}5$ giờ nên ta có phương trình:
  $$\dfrac{x}{40} - \dfrac{x}{50} = \dfrac{1}{2}.$$
- Nhân cả hai vế với $200$: $5x - 4x = 100 \implies x = 100$ (thoả mãn $x > 0$).
- **Kết luận:** Quãng đường AB dài $100\text{ km}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tổng của hai số tự nhiên liên tiếp bằng $47$. Tìm hai số đó.

<details>
<summary>Đáp án</summary>

Gọi số nhỏ là $x$ ($x \in \mathbb{N}$), số lớn là $x + 1$.
Ta có $x + (x + 1) = 47 \implies 2x = 46 \implies x = 23$. Hai số cần tìm là $23$ và $24$.

</details>

**Bài tập 2 (Thông hiểu).** Một mảnh vườn hình chữ nhật có chiều dài hơn chiều rộng $6\text{ m}$ và chu vi bằng $52\text{ m}$. Tính diện tích mảnh vườn đó.

<details>
<summary>Đáp án</summary>

Gọi chiều rộng là $x$ ($\text{m}, x > 0$), chiều dài là $x + 6$ ($\text{m}$).
Nửa chu vi: $x + (x + 6) = \dfrac{52}{2} = 26 \implies 2x = 20 \implies x = 10\text{ m}$.
Chiều dài là $16\text{ m}$. Diện tích mảnh vườn: $10 \cdot 16 = 160\text{ m}^2$.

</details>

**Bài tập 3 (Vận dụng).** Một xưởng may dự định mỗi ngày may $40$ chiếc áo. Nhờ cải tiến kĩ thuật, thực tế mỗi ngày xưởng may được $50$ chiếc áo nên đã hoàn thành sớm hơn dự định $2$ ngày. Hỏi theo kế hoạch xưởng phải may bao nhiêu chiếc áo?

<details>
<summary>Đáp án</summary>

Gọi tổng số áo phải may theo kế hoạch là $x$ (chiếc, $x \in \mathbb{N}^*$).
Thời gian dự định: $\dfrac{x}{40}$ (ngày); thời gian thực tế: $\dfrac{x}{50}$ (ngày).
Phương trình: $\dfrac{x}{40} - \dfrac{x}{50} = 2$.
Nhân cả hai vế với $200$: $5x - 4x = 400 \implies x = 400$ (chiếc áo).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nên lập **bảng phân tích $3$ cột** (ví dụ: Quãng đường – Vận tốc – Thời gian) trước khi viết phương trình.
- Đừng quên **đối chiếu điều kiện** của $x$ (dương, nguyên dương) và **đổi cùng đơn vị** (phút $\to$ giờ) trước khi kết luận.
</div>
