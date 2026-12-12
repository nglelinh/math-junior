---
layout: thtt_article
title: "Chứng minh định lí Fermat lớn, hành trình vĩ đại trong lịch sử toán học"
slug: "chung-minh-dinh-li-fermat-lon-hanh-trinh-vi-dai"
section: "Lịch sử toán học"
author: "Trần Hữu Bình Nguyên (HS 12 Toán 1, THPT chuyên Lê Quý Đôn, TP. Hồ Chí Minh)"
issue: 579
month: 9
year: 2025
magazine_pages: "39–42"
pages: "39–42"
lang: vi
permalink: /thtt/579/chung-minh-dinh-li-fermat-lon-hanh-trinh-vi-dai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/photo-andrew-wiles.webp' | relative_url }}" alt="Andrew Wiles và công trình Modular elliptic curves and Fermat's Last Theorem">
  <figcaption>Andrew Wiles và bài báo công bố chứng minh Định lí Fermat lớn (Annals of Mathematics, 1995).</figcaption>
</figure>

Tháng 5 năm 1995, chứng minh hoàn chỉnh Định lí Fermat lớn của **Andrew Wiles** chính thức được công bố trên *Annals of Mathematics*, khép lại hơn 350 năm tìm kiếm của nhân loại. Thành công ấy là kết tinh của nhiều thế hệ nhà toán học, từ ghi chú nổi tiếng trên lề sách của Fermat cho đến những đột phá lý thuyết số thế kỷ XX.

## Đôi nét về Fermat và dòng ghi chú trên lề sách

**Pierre de Fermat** (sinh ngày 20/8/1601 tại Beaumont-de-Lomagne, Pháp) là luật sư và thẩm phán tại Nghị viện Toulouse, nhưng dành trọn niềm đam mê cho toán học và trao đổi thư từ với Pascal, Descartes, Mersenne. Vì Fermat ít công bố công trình, con trai ông là Samuel de Fermat đã sưu tầm và xuất bản các ghi chú của cha sau khi ông mất.

Bên lề cuốn *Arithmetica* của Diophantus, Fermat ghi khẳng định rằng phương trình

$$a^n + b^n = c^n$$

không có nghiệm nguyên dương nào với mọi số nguyên $$n \ge 3$$, kèm lời chú thích nổi tiếng rằng ông có một chứng minh tuyệt vời nhưng lề giấy quá hẹp nên không thể viết hết ra.

## Những viên gạch đầu tiên và giải thưởng Wolfskehl

Chính Fermat đã dùng phương pháp xuống thang (giảm vô hạn) để phác thảo chứng minh cho trường hợp $$n = 4$$. Sau đó, **Leonhard Euler** (1753) giải quyết trường hợp $$n = 3$$, **Dirichlet** (1828) giải trường hợp $$n = 5$$, và **Gabriel Lamé** (1840) chứng minh cho $$n = 7$$. Trải qua gần hai thế kỷ, bài toán vẫn chỉ được giải cho một số ít giá trị riêng lẻ, khiến Eric Temple Bell từng bi quan rằng nền văn minh có thể kết thúc trước khi định lí được chứng minh.

Đầu thế kỷ XX, **Paul Wolfskehl** (1856–1906) sau khi đọc công trình của Ernst Kummer về định lí Fermat lớn đã tìm lại niềm đam mê sống và lập giải thưởng $$100\,000$$ Mác Đức (tương đương khoảng $$1,75$$ triệu USD ngày nay) cho người chứng minh được định lí.

## Andrew Wiles và mối liên hệ đột phá

**Andrew Wiles** (sinh ngày 11/4/1953 tại Cambridge, Anh) biết đến Định lí Fermat lớn từ năm 10 tuổi khi đọc sách ở thư viện và nuôi ước mơ giải quyết nó. Năm 1975, ông làm nghiên cứu sinh tại Đại học Cambridge dưới sự hướng dẫn của **John Coates**, chuyển sang nghiên cứu sâu về các **đường cong elliptic** — lĩnh vực tưởng chừng xa rời định lí Fermat nhưng hóa ra lại là chìa khóa quyết định.

Hai bước ngoặt mở đường cho chứng minh:

1. **Giả thuyết Taniyama–Shimura (1955):** Tại hội nghị toán học ở Tokyo, Yutaka Taniyama và Goro Shimura đề xuất rằng mọi đường cong elliptic $$y^2 = ax^3 + bx^2 + cx + d$$ (với hệ số hữu tỉ) đều gắn với một dạng modular.
2. **Đường cong Frey và định lí Ribet (1984–1986):** Gerhard Frey chỉ ra rằng nếu tồn tại nghiệm $$(a, b, c)$$ của $$x^n + y^n = z^n$$ ($$n > 2$$), thì đường cong elliptic Frey $$y^2 = x(x - a^n)(x + b^n)$$ sẽ dị thường đến mức không thể modular. Năm 1986, **Ken Ribet** chứng minh chặt chẽ điều này, tạo cầu nối hoàn chỉnh: *nếu giả thuyết Taniyama–Shimura đúng (cho đường cong bán ổn định) thì Định lí Fermat lớn đúng*.

## Tám năm bền bỉ và trái ngọt năm 1995

Từ năm 1986, Wiles âm thầm dốc toàn lực chứng minh giả thuyết Taniyama–Shimura bằng chiến lược quy nạp kết hợp biểu diễn Galois, lý thuyết Iwasawa rồi phương pháp Kolyvagin–Flach, nhờ **Nick Katz** kiểm tra kín các tính toán. Sau 7 năm, ông công bố chứng minh vào năm 1993, nhưng quá trình phản biện phát hiện một lỗ hổng nghiêm trọng trong bước Kolyvagin–Flach.

Sau hơn một năm căng thẳng sửa chữa (cùng cộng sự Richard Taylor), vào tháng 9/1994 Wiles bất ngờ nhận ra rằng chính phần không hoàn hảo của Kolyvagin–Flach lại là mảnh ghép giúp lý thuyết Iwasawa vận hành trọn vẹn. Tháng 5/1995, hai bài báo dài 130 trang được đăng trên *Annals of Mathematics*, khép lại hành trình 358 năm vĩ đại của lịch sử toán học.

## Tài liệu tham khảo

1. Singh S. (2013), *Fermat's Last Theorem*, Harper Collins Publisher.
2. Bell E. T. (1937), *Men of Mathematics*, Internet Archive edition.
3. Chernick J. (1939), *On Fermat's simple theorem*, Bull. AMS, 45(4), 269–274.
4. Lê Quang Ánh (2018), *Định lý cuối cùng của Fermat*, NXB Tổng hợp TP. Hồ Chí Minh.
5. Cox D. A. (1994), *Introduction to Fermat's Last Theorem*, Amer. Math. Monthly, 101(1), 3–14.
