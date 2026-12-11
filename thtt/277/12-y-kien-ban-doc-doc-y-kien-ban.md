---
layout: thtt_article
title: "Ý kiến bạn đọc — Đọc ý kiến... bạn!"
slug: "12-y-kien-ban-doc-doc-y-kien-ban"
section: "Ý kiến bạn đọc"
author: "Nguyễn Đức Tấn (Tp Hồ Chí Minh)"
issue: 277
month: "07"
year: 2000
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/277/12-y-kien-ban-doc-doc-y-kien-ban/
---

Trong bài *"Hình học hóa nội dung và cách giải một số bài toán Đại số"* (tạp chí THTT số 202 (4/1994)) có bài toán: *"Tìm giá trị nhỏ nhất của hàm số $y = \sqrt{x^2 - x + 1} + \sqrt{x^2 - \sqrt{3}\,x + 1}$"*. Tác giả cho đáp số $y = 2$ và đến bài *"Ý kiến bạn đọc"* (Tạp chí THTT số 225 (3/1995)), nhóm học sinh 10A trường PTTH Nguyễn Trãi, quận Ba Đình, Hà Nội đã giải hoàn chỉnh bài toán và cho kết quả giá trị nhỏ nhất của hàm số $y$ là $(\sqrt{3} + 1)\left(\sqrt{2} - \sqrt{3}\right)$. Thực ra kết quả này được thu gọn là $\sqrt{2}$. Như vậy giữa $2$ và $\sqrt{2}$ chỉ là sự nhầm lẫn trong in ấn hoặc ghi chép. Hơn nữa lời giải bài toán các bạn đưa ra hơi dài và phức tạp. Tôi xin đề xuất lời giải ngắn gọn hơn như sau:

Trên mặt phẳng tọa độ xét các điểm $M(x; 0)$; $A\left(\dfrac{1}{2};\; \dfrac{\sqrt{3}}{2}\right)$; $B\left(\dfrac{\sqrt{3}}{2};\; \dfrac{-1}{2}\right)$.

Dễ thấy $A, B$ cố định nằm khác phía nhau đối với trục hoành, $M$ chạy trên trục hoành.

Ta có: $MA + MB \ge AB$

$$\begin{aligned}
&\Leftrightarrow \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(0 - \frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x - \frac{\sqrt{3}}{2}\right)^2 + \left(0 + \frac{1}{2}\right)^2} \ge \sqrt{\left(\frac{1}{2} - \frac{\sqrt{3}}{2}\right)^2 + \left(\frac{\sqrt{3}}{2} + \frac{1}{2}\right)^2} \\
&\Leftrightarrow \sqrt{x^2 - x + 1} + \sqrt{x^2 - \sqrt{3}\,x + 1} \ge \sqrt{2}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow M$ là giao điểm của đoạn thẳng $AB$ và trục hoành.

Vậy giá trị nhỏ nhất của hàm số $y$ là $\sqrt{2}$.

Từ lời giải trên cho ta lời giải bài toán tổng quát:

*Tìm giá trị nhỏ nhất của hàm số $y = \sqrt{(x - a)^2 + b^2} + \sqrt{(x - c)^2 + d^2}$ trong đó $a, b, c, d$ là hằng số.*

Xét các điểm $M(x; 0)$, $A(a;\; |b|)$, $B(c;\; -|d|)$.

Dễ thấy $A, B$ cố định nằm khác phía đối với trục hoành, $M$ chạy trên trục hoành.

Ta có $MA + MB \ge AB$

$$\begin{aligned}
&\Leftrightarrow \sqrt{(x - a)^2 + (0 - |b|)^2} + \sqrt{(x - c)^2 + (0 + |d|)^2} \ge \sqrt{(a - c)^2 + (|b| + |d|)^2} \\
&\Leftrightarrow \sqrt{(x - a)^2 + b^2} + \sqrt{(x - c)^2 + d^2} \ge \sqrt{(a - c)^2 + (|b| + |d|)^2}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow M$ là giao điểm của đoạn thẳng $AB$ và trục hoành.

Vậy giá trị nhỏ nhất của hàm số $y$ là $\sqrt{(a - c)^2 + (|b| + |d|)^2}$.

Các bạn đọc có đồng ý với ý kiến của tôi không?

> **LTS:** Chắc các bạn đều đồng ý với ý kiến của tác giả. Khi giải bài toán loại này, tác giả đã "khôn" hơn các bạn học sinh 10A, trường THPT Nguyễn Trãi khi chọn $A$ và $B$ khác phía trục hoành để khỏi thực hiện phép đối xứng trục và tiếp tục tổng quát hóa bài toán. Chúng ta sẽ cùng đi tiếp nữa để tìm lời giải cho bài toán sau đây:
>
> *"Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \sqrt{(x - a)^2 + b^2} + \sqrt{(x - c)^2 + d^2}$ với $x \in [\alpha; \beta]$."*
>
> Trước hết các bạn thử tìm giá trị lớn nhất và nhỏ nhất của hàm số
> $$y = \sqrt{\cos^2 x - 2\cos x + 10} + \sqrt{\cos^2 x + 6\cos x + 10}.$$
> Mong nhận được nhiều ý kiến trao đổi. — *THTT*

## Đón đọc TH&TT số 278

Tạp chí tháng 8/2000 sẽ đưa tới các bạn:
- Giới thiệu các cuộc thi bằng gửi thư của các nước.
- Giải đáp các bài toán khó trong các đề thi tuyển sinh Đại học năm 2000.
- Kết quả kì thi IMO 41 của Đội tuyển học sinh Việt Nam.
- 7 bài toán với giải thưởng 1 triệu USD cho mỗi bài.
- Những chuyên mục thường xuyên với nhiều thông tin bổ ích. Ai sẽ được nhận quà sinh nhật của Câu lạc bộ gặp nhau qua ngày sinh?
