---
layout: thtt_article
title: "Josèphe và hai người muốn sống"
slug: "06-josephe-va-hai-nguoi-muon-song"
section: "Giai thoại toán học"
author: "Phan Thanh Quang"
issue: 193
month: "7"
year: 1993
magazine_pages: "6"
pages: "6"
lang: vi
permalink: /thtt/193/06-josephe-va-hai-nguoi-muon-song/
---

Toán học và Lịch sử cổ đại hình như có một duyên nợ gì với nhau. Rất nhiều bài toán độc đáo gắn liền với giai thoại về một Hoàng đế, một vĩ nhân thời Cổ Hy–La, thời Cổ Trung Hoa, hoặc một câu chuyện lí thú về sinh hoạt cung đình, hội hè, đình đám dân gian (chuyện Hoàng đế IBN AL KUZ cân vàng; Hàn Tín điểm binh; Ba tên cướp của Trần Cửu Châu; Bàn cờ tướng của Ấn Độ; Bài toán về tuổi khắc trên mộ Điôphăng v.v...).

Sau đây là một giai thoại toán học thời Cổ Hi Lạp: Vespasien là Hoàng đế La Mã từ năm 69 đến 79 theo Công lịch. Ông ta có đức tính kiên nghị, nhưng cũng có lối sinh hoạt «bình dân», thích hài hước một cách dân dã. Ông đặt nền móng cho một cấu trúc nhà nước đế quốc quy mô: lập viện dân biểu, xây dựng nền tài chính. Chính ông là người cho xây dựng nhà hát lộ thiên Colisée vĩ đại, chứa được 8 vạn khán giả. Ở đó các người tử vì đạo bị ném cho thú dữ ăn. Ông ta đàn áp cuộc nổi dậy của người Gô-loa. Một hôm, thấy con trai là Titus ngạc nhiên về sắc thuế đánh cả vào nhà vệ sinh, ông đưa cho Titus ngửi một đồng tiền mà nói rằng «Con ngửi xem, đồng tiền không có mùi gì!»

Thời ấy có Josèphe là nhà viết sử bị Vespasien truy nã. Tục truyền rằng năm 67 Công lịch, Vespasien tìm được hang ẩn náu của Josèphe và 40 người Do Thái. Vespasien kêu gọi 41 người ra hàng nếu không sẽ tàn sát tất cả. Đa số muốn tự sát, quyết không đầu hàng. Chỉ có hai người nói riêng với Josèphe là muốn đầu hàng để sống, vì hoàn cảnh riêng. Josèphe thông cảm với hai người đó và đặt ra một «quy tắc» như sau:

Tất cả đứng thành vòng tròn. Người số $1$ cầm dao đếm $1$, rồi đưa sang người số $2$. Người số $2$ đếm $2$, rồi đưa sang người số $3$ để đếm số $3$. Ai đếm số $3$ thì tự sát ngay. Người thứ $4$ cầm dao và bắt đầu lại đếm số $1$, người thứ $5$ đếm số $2$, người thứ $6$ đếm số $3$ rồi tự sát v.v..., cứ thế mà tiếp tục từ vòng này qua vòng khác (người nào chết rồi hiển nhiên là không đếm được nữa). Cuối cùng còn lại hai người muốn sống.

*Hỏi Josèphe phải sắp xếp cho hai người muốn sống ở vị trí nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/photos/josephe.webp' | relative_url }}" alt="Minh họa vòng tròn bài toán Josèphe">
  <figcaption>Minh họa bài toán vòng tròn Josèphe (tr. 6)</figcaption>
</figure>

Đây là một bài toán *không thể đặt thành phương trình được*. Cách giải bài toán này cũng tương tự như cách lập bảng số nguyên tố bằng cách viết ra tất cả các số tự nhiên, rồi «nhặt ra» từng số nguyên tố lần lượt từ nhỏ đến lớn.

Bạn hãy vẽ vòng tròn, đặt vào đó $41$ mẩu giấy để tiến hành «phép thử». Trong vòng đầu bạn sẽ thấy các người tự sát mang số $3, 6, 9, \dots, 36, 39$ (bội của $3$). Người số $40$ lấy dao của người $39$ (đã chết) đếm $1$, rồi đưa cho người số $41$ v.v...

- Trong vòng hai, các người sau đây tự sát: $1, 5, 10, 14, 19, 23, 28, 32, 37$ và $41$.
- Trong vòng ba còn $18$ người và có $6$ người tự sát mang số $7, 13, 20, 26, 34$ và $40$.
- Trong vòng bốn có $4$ người chết mang số $8, 17, 29$ và $38$.
- Trong vòng năm có $2$ người chết mang số $21$ và $25$.
- Trong vòng sáu có $2$ người chết mang số $2$ và $22$.
- Trong vòng bảy có $2$ người chết mang số $4$ và $35$.

Cuối cùng hai người sống sót còn lại là số $16$ và $31$.

Vậy Josèphe phải xếp hai người muốn sống vào số $16$ và $31$.

Bachet, một nhà toán học, đã thử tìm công thức tổng quát cho bài toán này, bằng cách lập bảng quan sát trường hợp $4$ người, $5$ người, đến $1000$ người, nhưng đành bó tay! Cho tới nay vẫn chưa có câu trả lời cho câu hỏi:

«Bài toán này thuộc loại bài toán không giải được hay là bài toán chưa giải được?»
