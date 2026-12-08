---
layout: post
title: "Giải bài toán bằng cách lập hệ phương trình"
chapter: '25'
order: 4
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Sử dụng hai ẩn x, y để lập hệ hai phương trình giải các bài toán thực tế về số tự nhiên, chuyển động, làm chung công việc và phần trăm."
---

Nhiều bài toán thực tế có **hai đại lượng chưa biết** (như vận tốc ca nô và vận tốc dòng nước, hay năng suất của hai vòi nước). Đặt cả hai làm ẩn $x$ và $y$ giúp viết phương trình tự nhiên, mạch lạc hơn nhiều so với chỉ đặt một ẩn!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chọn hai ẩn $x, y$ và đặt điều kiện thích hợp cho từng ẩn;
- dịch hai dữ kiện độc lập trong bài toán thành hai phương trình của hệ;
- giải thành thạo các dạng kinh điển: **chuyển động dòng nước**, **làm chung công việc**, **tỉ lệ phần trăm**.

</div>

## Các mô hình bài toán thường gặp

1. **Chuyển động trên dòng nước:** Gọi vận tốc thực của ca nô là $x$, vận tốc dòng nước là $y$ ($x > y > 0$). Khi đó $v_{\text{xuôi}} = x + y$ và $v_{\text{ngược}} = x - y$.
2. **Làm chung công việc:** Coi toàn bộ công việc là $1$ đơn vị. Nếu đội 1 làm xong trong $x$ ngày, đội 2 làm xong trong $y$ ngày ($x, y > 0$) thì mỗi ngày hai đội làm được $\dfrac{1}{x}$ và $\dfrac{1}{y}$ công việc.
3. **Thay đổi theo phần trăm:** Giá tăng $p\%$ thành $(1 + 0{,}01p)x$; giảm $p\%$ thành $(1 - 0{,}01p)x$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán làm chung công việc).** Hai vòi nước cùng chảy vào một bể không có nước thì sau $6$ giờ đầy bể. Nếu mở riêng vòi 1 trong $2$ giờ rồi khoá lại, mở tiếp vòi 2 trong $3$ giờ thì chỉ được $\dfrac{2}{5}$ bể. Hỏi mỗi vòi chảy riêng bao lâu đầy bể?

- Gọi thời gian chảy riêng đầy bể của vòi 1 và vòi 2 lần lượt là $x$ và $y$ (giờ, $x > 6, y > 6$).
- Trong $1$ giờ, vòi 1 chảy $\dfrac{1}{x}$ bể, vòi 2 chảy $\dfrac{1}{y}$ bể. Ta có hệ:
  $$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{6} \\[4pt] \dfrac{2}{x} + \dfrac{3}{y} = \dfrac{2}{5}. \end{cases}$$
- Đặt $u = \dfrac{1}{x}$, $v = \dfrac{1}{y}$: $\begin{cases} u + v = \dfrac{1}{6} \\ 2u + 3v = \dfrac{2}{5}. \end{cases}$
- Nhân (1) với $2$ rồi trừ (2) cho (1): $v = \dfrac{2}{5} - \dfrac{1}{3} = \dfrac{1}{15} \implies y = 15$ giờ.
- Suy ra $u = \dfrac{1}{6} - \dfrac{1}{15} = \dfrac{1}{10} \implies x = 10$ giờ.
Vậy vòi 1 chảy riêng hết $10$ giờ, vòi 2 chảy riêng hết $15$ giờ.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tổng của hai số bằng $50$ và hiệu của chúng bằng $14$. Tìm hai số đó bằng cách lập hệ phương trình.

<details>
<summary>Đáp án</summary>

$\begin{cases} x + y = 50 \\ x - y = 14 \end{cases} \implies x = 32, \; y = 18$.

</details>

**Bài tập 2 (Thông hiểu).** Một chiếc ca nô đi xuôi dòng một khúc sông dài $60\text{ km}$ hết $2$ giờ và đi ngược dòng khúc sông đó hết $3$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.

<details>
<summary>Đáp án</summary>

Gọi $x, y$ ($\text{km/h}$) lần lượt là vận tốc riêng và vận tốc dòng nước ($x > y > 0$).
Ta có $v_{\text{xuôi}} = x + y = \dfrac{60}{2} = 30$, và $v_{\text{ngược}} = x - y = \dfrac{60}{3} = 20$.
Cộng hai phương trình: $2x = 50 \implies x = 25\text{ km/h}$ và $y = 5\text{ km/h}$.

</details>

**Bài tập 3 (Vận dụng).** Hai trường A và B có tổng cộng $420$ học sinh tham gia quyên góp. Biết số học sinh tham gia của trường A tăng $10\%$ và trường B giảm $10\%$ so với đợt trước, nên tổng số học sinh đợt này nhiều hơn đợt trước $2$ em (tức đợt trước có $418$ em; hay nói cách khác: biết đợt 1 cả hai trường có $420$ em, đợt 2 trường A tăng $10\%$, trường B tăng $20\%$ nên có $480$ em). Tính số học sinh mỗi trường ở đợt 1.

<details>
<summary>Đáp án</summary>

Gọi số học sinh đợt 1 của trường A và B lần lượt là $x, y$ ($x, y \in \mathbb{N}^*$).
Ta có hệ: $\begin{cases} x + y = 420 \\ 1{,}1x + 1{,}2y = 480. \end{cases}$
Nhân (1) với $1{,}1$: $1{,}1x + 1{,}1y = 462$. Trừ (2) cho (1'): $0{,}1y = 18 \implies y = 180$ em, và $x = 240$ em.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Có $2$ ẩn chưa biết $\implies$ tìm đúng $2$ mối quan hệ độc lập trong đề bài.
- Với hệ có $\dfrac{1}{x}, \dfrac{1}{y}$, đặt ẩn phụ $u = \dfrac{1}{x}, v = \dfrac{1}{y}$ để đưa về hệ bậc nhất quen thuộc.
</div>
