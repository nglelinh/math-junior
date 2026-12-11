---
layout: thtt_article
title: "Câu lạc bộ: Kết quả Cuộc chơi đầu thiên niên kỷ — Ai biết nhiều hơn? — Sai lầm ở đâu? — Băn khoăn?"
slug: "12-cau-lac-bo"
section: "Câu lạc bộ"
author: "CLB, Ngọc Mai, Kihivi, Nguyễn Văn Hiến"
issue: 295
month: "01"
year: 2002
magazine_pages: "24 & Bìa 3"
pages: "24, Bìa 3"
lang: vi
permalink: /thtt/295/12-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Kết quả Cuộc chơi đầu thiên niên kỷ

Tiến sĩ Nguyễn Minh Hà cười sung sướng khi thấy bạn Nguyễn Văn Tâm (số nhà 52 ấp I, thị trấn Hộ Phòng, Giá Rai, Bạc Liêu) đoán người trong ảnh mới $27$ tuổi hơn (?). Tiến sĩ Nguyễn Minh Hà xin trao quà riêng cho bạn Tâm. Thực ra, ảnh đó chụp năm 1998, khi TS $43$ tuổi.

Câu lạc bộ xin trao thưởng cho $3$ bạn:
1. Nguyễn Mạnh Quân, tiểu khu 3, thị trấn Neo, Yên Dũng, Bắc Giang;
2. Dương Đức Kiên, 11A2, THPT Yên Lạc 2, Vĩnh Phúc;
3. Nguyễn Thị Tâm, 11A1, THPT Yên Dũng I, Bắc Giang.

Cảm ơn các bạn và mời các bạn tham gia cuộc chơi mới *"Ai biết nhiều hơn?"*. Mỗi kì có $5$ giải thưởng cho $5$ bạn nhanh nhất, tài trí nhất! — **CLB**

## Cuộc chơi mới: Ai biết nhiều hơn? — Kì thứ nhất: Tên – Quê hương – Năm sinh

Suốt năm 2002, CLB xin mời các bạn tham gia cuộc chơi *"Ai biết nhiều hơn?"* gồm $12$ kì thi tài rất thú vị. Mỗi kì, CLB sẽ thưởng cho $5$ bạn giỏi nhất và nhanh nhất.

Ở bảng thống kê dưới đây "hơi bị lộn xộn", bạn hãy điều chỉnh lại cho đúng nhé! Qua đó, bạn đã giới thiệu với mọi người $5$ nhà toán học cùng với quê hương và năm sinh đấy! *(Xem thêm ảnh chân dung đánh số 1–5 bên dưới.)*

| Nhà toán học | Quê hương | Năm sinh |
| --- | --- | --- |
| Viét (Viète F.) | Anh | 1805 |
| Đirichlê (Dirichlet P.) | Pháp | 1643 |
| Niutơn (Newton I.) | Đức | 1540 |
| Ơle (Euler L.) | Ý | 1707 |
| Cácđanô (Cardano G.) | Thụy Sĩ | 1501 |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/photo-12-chan-dung-5-nha-toan-hoc.webp' | relative_url }}" alt="Chân dung 5 nhà toán học đánh số từ 1 đến 5">
  <figcaption>5 nhà toán học cần ghép đúng tên, quê hương và năm sinh</figcaption>
</figure>

*(Ngọc Mai)*

## Sai lầm ở đâu? — Kết quả: Bạn có phải ra tay không?

Tất cả các bạn đều phát hiện ra cả hai lời giải đều sai vì tưởng rằng:
$$7^{7^7} = (7^7)^7 = 7^{7 \times 7} = 7^{49}.$$
Ở lời giải thứ hai lại còn sai thêm khi cho rằng $7^{7^7}$ có chữ số tận cùng là $7$ (thật ra chữ số tận cùng là $3$).

Lời giải đúng dựa trên nhận xét: với $k \in \mathbb{N}$ thì $7^{4k}$ có chữ số tận cùng là $1$ nên $7^{4k+3}$ có chữ số tận cùng là $3$. Từ đó: $7^7 \equiv (-1)^7 \pmod{4}$. Tương tự, vì $7^{7^7} \equiv -1 \pmod{4}$ nên $7^{7^{7^7}}$ cũng có chữ số tận cùng là $3$. Suy ra:
$$\left(7^{7^{7^7}} - 7^{7^7}\right) \vdots 10.$$

Một số bạn còn chứng minh được $\left(7^{7^{7^7}} - 7^{7^7}\right) \vdots 7^{7^7} \cdot 2400$ nhờ nhận xét $7^{7^7} \equiv 7^7 \pmod{4}$, nên đặt $a = 7^7$ thì tồn tại $k$ nguyên dương sao cho $7^{7^7} = 4k + a \implies 7^{7^{7^7}} - 7^{7^7} = 7^{4k+a} - 7^a = 7^a\big[(7^4)^k - 1\big] = 7^{7^7}\big[(7^4)^k - 1\big]$ và lưu ý $7^4 - 1 = 2400$.

Xin trao thưởng cho các bạn Trần Kiên Trung (10A1, khối chuyên Toán–Tin, ĐH Vinh), Hoàng Lê Duy (8H, THCS Trần Hưng Đạo, TX. Quảng Ngãi — bạn Duy còn nêu kết quả: *"Nếu $m, n \in \mathbb{Z}$ và cùng chẵn hoặc cùng lẻ thì $(7^{7^n} - 7^{7^m}) \vdots 10$"*, các bạn thử kiểm tra nhé!) và tặng thưởng thêm cho bạn Trịnh Thị Thanh Huyền (THCS Lang Sơn, Hạ Hòa, Phú Thọ) vì bài thơ:

> Mạo muội mình thử ra tay
> Bởi cả hai cách đều sai quá chừng
> Bạn ơi! Đây lũy thừa tầng
> Sao đưa vào ngoặc cho lòng thêm đau?

*(Kihivi)*

## Băn khoăn?

Trong cuốn sách *"Tuyển tập 250 bài toán đại số. Bồi dưỡng học sinh giỏi toán cấp 2"* của tác giả V.Đ.M (In lần thứ 4) có bài toán 234:

*"Tìm giá trị lớn nhất của biểu thức: $D = -5x^2 - 2xy - 2y^2 + 14x + 10y - 1$."*

Với lời giải như sau:

Ta viết:
$$D = -(x^2 + 2xy + y^2) - (4x^2 - 14x) - (y^2 - 10y) - 1 = \frac{145}{4} - (x + y)^2 - \left(2x - \frac{7}{2}\right)^2 - (y - 5)^2$$
$$\implies D \le \frac{145}{4}.$$
Dấu bằng xảy ra $\iff \begin{cases} x + y = 0 \\ 2x - \dfrac{7}{2} = 0 \\ y - 5 = 0 \end{cases} \iff \begin{cases} x = -y \\ x = \dfrac{7}{4} \\ y = 5 \end{cases}$ không thỏa mãn.

Vậy giá trị lớn nhất của $D$ không tồn tại.

Chúng tôi rất băn khoăn về lời giải này vì đã tìm ra một kết quả khác. Còn các bạn thì sao?

*(Nguyễn Văn Hiến, GV THCS Quỳnh Châu, Quỳnh Phụ, Thái Bình)*
