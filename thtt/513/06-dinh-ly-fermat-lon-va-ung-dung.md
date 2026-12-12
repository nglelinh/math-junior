---
layout: thtt_article
title: "Định lý Fermat lớn và ứng dụng"
slug: 06-dinh-ly-fermat-lon-va-ung-dung
section: "Lịch sử toán học"
author: "Hoàng Ngự Huấn (Đại học Mỏ - Địa chất, Hà Nội)"
issue: 513
month: "03"
year: 2020
magazine_pages: "17–21"
pages: [19, 20, 21, 22, 23]
lang: vi
permalink: /thtt/513/06-dinh-ly-fermat-lon-va-ung-dung/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Mục Lịch sử toán học">
</figure>

## 1. Mở đầu

Định lý cuối cùng của Fermat (*Fermat's Last Theorem*) đã thử thách trí tuệ của giới toán học suốt 350 năm trước khi được Giáo sư Andrew Wiles chứng minh hoàn chỉnh vào năm 1994. Đến năm 2016, ông sang Na Uy nhận giải thưởng Abel trị giá 700.000 USD [1]. Trong lịch sử toán học, hiếm có định lý nào sở hữu nhiều câu chuyện đặc sắc và có sức ảnh hưởng sâu rộng như vậy.

## 2. Tác giả định lý là nhà toán học nghiệp dư

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-fermat.webp' | relative_url }}" alt="Chân dung Pierre de Fermat (1601–1665)">
<figcaption>Pierre de Fermat (1601 – 1665)</figcaption>
</figure>

Luật sư Pierre de Fermat (1601 – 1665) sinh trưởng trong một gia đình thương gia khá giả ở Toulouse, Tây Nam nước Pháp. Năm 30 tuổi, ông được bầu làm Ủy viên Công tố thành phố và suốt 17 năm cuối đời giữ cương vị Ủy viên Hội đồng Tư vấn nghị viện thành phố. Tuy bận rộn với công việc tư pháp (nhà toán học Digby từng nhắc trong thư về sự bận rộn và các trọng án mà Fermat xét xử), ông lại dành niềm say mê lớn cho các tác phẩm toán học Hy Lạp cổ đại và để lại dấu ấn quan trọng trong nhiều ngành như Giải tích, Xác suất, Lý thuyết số,... Fermat được mệnh danh là "Hoàng tử của những người nghiệp dư".

## 3. Định lí có nội dung rất dễ hiểu

Khác với nhiều định lý ở bậc đại học đòi hỏi nền tảng chuyên sâu mới hiểu nổi phát biểu (như định lý Kronecker–Capelli trong đại số tuyến tính), định lý lớn Fermat có phát biểu đơn giản đến mức một học sinh lớp 6 cũng nắm được:

*Không tồn tại bộ ba số nguyên dương $x, y, z$ nào thỏa mãn phương trình*

$$x^n + y^n = z^n$$

*với mọi số tự nhiên $n > 2$.*

Tuy nội dung ngắn gọn như vậy, nhưng để theo dõi trọn vẹn chứng minh hiện đại của nó đòi hỏi kiến thức chuyên sâu bậc cao của lý thuyết số.

## 4. Sự xuất hiện của định lí bắt đầu từ một ghi chú bên lề một cuốn sách

Câu chuyện khởi nguồn từ tác phẩm *Số học* (*Arithmetica*) của nhà toán học Hy Lạp cổ đại Diophantus (thế kỷ III trước Công nguyên). Cuộc đời ông được lưu truyền qua bài toán bia mộ quen thuộc (tính ra Diophantus thọ 84 tuổi: $\frac{1}{6}$ thời thơ ấu, $\frac{1}{12}$ đến khi mọc râu, $\frac{1}{7}$ nữa thì kết hôn, 5 năm sau sinh con trai, con trai mất khi sống bằng nửa tuổi cha, và ông sống thêm 4 năm nữa).

Năm 1621, bản dịch tiếng Latinh cuốn *Arithmetica* ra mắt với hơn 100 bài toán kèm lời giải. Khoảng năm 1630, khi đọc sách, Fermat ghi chú bên lề rằng không thể tách một lập phương thành tổng hai lập phương, một lũy thừa bậc bốn thành tổng hai lũy thừa bậc bốn, hay tổng quát bất kỳ lũy thừa bậc $n > 2$ nào thành tổng hai lũy thừa cùng bậc, đồng thời khẳng định ông đã tìm ra một chứng minh tuyệt diệu nhưng lề sách quá hẹp để chép lại. Hơn 30 năm sau khi Fermat mất, cuốn sách cùng các ghi chú của ông mới được xuất bản và định lý từ đó được công bố rộng rãi.

## 5. Định lí cuốn hút một số lượng đông đảo các nhà toán học chuyên và không chuyên tham gia tìm kiếm lời giải

Trong suốt nhiều thế kỷ, tiến triển đối với định lý lớn Fermat rất chậm chạp:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-euler.webp' | relative_url }}" alt="Chân dung Leonhard Euler (1707–1783)">
<figcaption>Leonhard Euler (1707 – 1783)</figcaption>
</figure>

- **Leonhard Euler** (1707 – 1783) chứng minh thành công cho trường hợp $n = 3$ và $n = 4$.
- **Peter Gustav Lejeune Dirichlet** (1805 – 1859) chứng minh trường hợp $n = 5$ vào năm 1828.
- **Gabriel Lamé** chứng minh trường hợp $n = 7$ vào năm 1840.

Như vậy, sau hai thế kỷ, bài toán mới chỉ được giải quyết cho $n = 3, 4, 5, 7$, khiến sử gia toán học E. T. Bell từng nhận xét bi quan rằng nền văn minh nhân loại có thể kết thúc trước khi định lý được chứng minh.

Đến năm 1908, định lý bất ngờ gây tiếng vang lớn nhờ tiến sĩ toán học kiêm nhà công nghiệp Đức **Paul Wolfskehl**. Trong một đêm định kết liễu đời mình vì biến cố cá nhân, ông tình cờ đọc công trình của Kummer về định lý lớn Fermat và bị cuốn hút đến mức quên luôn ý định tự tử. Biết ơn toán học, ông lập **giải thưởng Wolfskehl** trị giá 100.000 Mác (tương đương khoảng 1,75 triệu USD) tặng cho người chứng minh được định lý. Ngay trong năm đầu tiên, Đại học Göttingen nhận tới 621 bản "lời giải", và trong vài năm chồng thư cao tới 3 mét, nhưng tất cả đều có sai sót.

## 6. Ý kiến của ông Vua Toán học về Định lý lớn Fermat

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-gauss.webp' | relative_url }}" alt="Chân dung Carl Friedrich Gauss (1777–1855)">
<figcaption>Carl Friedrich Gauss (1777 – 1855)</figcaption>
</figure>

Nhà toán học vĩ đại người Đức **Carl Friedrich Gauss** (1777 – 1855) lại tỏ ra dè dặt với bài toán này. Trong thư gửi bạn, ông bày tỏ rằng định lý Fermat giống như một mệnh đề cô lập ít gây hứng thú, vì người ta có thể đặt ra vô số mệnh đề tương tự mà chưa thể chứng minh hay bác bỏ. Nhờ sự tỉnh táo ấy, Gauss không sa vào bài toán vượt quá công cụ toán học của thời đại mình.

## 7. Con gà đẻ trứng vàng của toán học hiện đại

Dù lâu dài chưa tìm ra lời giải, chính những nỗ lực chinh phục định lý lớn Fermat đã khai sinh nhiều nhánh lý thuyết mới mẻ trong đại số và lý thuyết số hiện đại — vì thế giới toán học gọi định lý này là "con gà đẻ trứng vàng của toán học hiện đại".

## 8. Phút thứ 89

### 8.1. Một giả thuyết vượt thời đại

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-shimura.webp' | relative_url }}" alt="Chân dung Goro Shimura (1930–2019)">
<figcaption>Goro Shimura (1930 – 2019)</figcaption>
</figure>

Vào thập niên 1950, hai nhà toán học trẻ Nhật Bản là **Yutaka Taniyama** (1927 – 1958) và **Goro Shimura** (1930 – 2019) đề xuất **giả thuyết Taniyama–Shimura**, liên kết hai lĩnh vực tưởng chừng hoàn toàn tách biệt: các đường cong elliptic có phương trình dạng

$$y^2 = x^3 + ax^2 + bx + c \quad (a, b, c \in \mathbb{Z})$$

và các dạng modular (tồn tại trong không gian hình học phi Euclid, vốn khởi nguồn từ Henri Poincaré, 1854 – 1912).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-taniyama.webp' | relative_url }}" alt="Chân dung Yutaka Taniyama (1927–1958)">
<figcaption>Yutaka Taniyama (1927 – 1958)</figcaption>
</figure>

Giáo sư Barry Mazur (Đại học Harvard) nhận xét rằng lúc mới xuất hiện, giả thuyết này quá kỳ lạ nên ít được chú ý, bởi giới nghiên cứu đường cong elliptic và giới nghiên cứu dạng modular gần như không giao thoa, thế nhưng giả thuyết Taniyama–Shimura lại bắc cầu nối trực tiếp giữa hai thế giới đó.

### 8.2. Giả thuyết của Gerhard Frey

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-frey.webp' | relative_url }}" alt="Chân dung Gerhard Frey (Sinh năm 1944)">
<figcaption>Gerhard Frey (Sinh năm 1944)</figcaption>
</figure>

Mùa thu năm 1984, tại hội nghị ở trung tâm Oberwolfach (rừng Đen, Đức), nhà toán học **Gerhard Frey** thuyết trình và nêu nhận xét mang tính đột phá: nếu giả thuyết Taniyama–Shimura đúng thì định lý lớn Fermat sẽ được suy ra.

### 8.3. Định lý của Ken Ribet

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-ribet.webp' | relative_url }}" alt="Chân dung Ken Ribet (Sinh năm 1948)">
<figcaption>Ken Ribet (Sinh năm 1948)</figcaption>
</figure>

Giáo sư **Ken Ribet** (Đại học California) ban đầu coi nhận xét của Frey như một lời nói vui, nhưng sau một năm miệt mài nghiên cứu, ông đã chứng minh chặt chẽ mối liên hệ đó. Từ đây, việc chứng minh định lý lớn Fermat quy về chứng minh giả thuyết Taniyama–Shimura (cho đường cong elliptic nửa ổn định).

### 8.4. Giấc mơ lớn của một cậu bé 10 tuổi

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/portrait-wiles.webp' | relative_url }}" alt="Chân dung Andrew Wiles (Sinh năm 1953)">
<figcaption>Andrew Wiles (Sinh năm 1953)</figcaption>
</figure>

Năm lên 10 tuổi, **Andrew Wiles** tình cờ đọc cuốn *Bài toán cuối cùng* của E. T. Bell tại thư viện thành phố Milton và ấp ủ ước mơ giải quyết định lý Fermat. Trưởng thành, ông học xuất sắc và bảo vệ luận án tiến sĩ về đường cong elliptic tại Đại học Cambridge, sau đó trở thành Giáo sư toán tại Đại học Princeton (Mỹ).

### 8.5. Những năm ẩn cư trên gác xép

Sau kết quả của Ken Ribet, Andrew Wiles âm thầm làm việc suốt 7 năm trên căn gác áp mái để tìm lời giải. Ông ví quá trình nghiên cứu toán học như bước vào một lâu đài tối đen, lần mò đồ đạc trong từng căn phòng cho đến khi tìm được công tắc đèn, rồi lại bước sang căn phòng tối tiếp theo. Tháng 6 năm 1993, tại hội thảo lý thuyết số ở Đại học Cambridge, kết thúc 3 buổi thuyết trình công bố bản chứng minh dài 200 trang, Wiles tuyên bố giản dị rằng ông tin mình đã chứng minh xong định lý Fermat.

### 8.6. Có một khe hở

Bản thảo của Wiles được gửi tới 6 chuyên gia hàng đầu phản biện. Nhà toán học **Nick Katz** phát hiện một lỗ hổng logic nghiêm trọng trong chứng minh. Wiles phải mất thêm hơn một năm nỗ lực (cùng sự hỗ trợ của Richard Taylor) để lấp kín khe hở này. Hai công trình dài 130 trang được đăng trên tạp chí *Annals of Mathematics* tháng 5 năm 1995, khép lại hành trình hơn 350 năm. Ken Ribet ca ngợi đây là sự tổng hợp hoàn hảo của toán học hiện đại.

## 9. Fermat có thực sự chứng minh được định lý của mình?

Với công cụ toán học thế kỷ XVII, nhiều khả năng Fermat chưa có một chứng minh hoàn chỉnh. Bản thân ông cũng từng có nhận định sai thú vị khi cho rằng các **số Fermat**

$$F_n = 2^{2^n} + 1$$

luôn là số nguyên tố (đúng với $n = 0, 1, 2, 3, 4$, nhưng gần 100 năm sau Euler chỉ ra $F_5$ chia hết cho $641$). Cho đến nay, sau $F_4$ người ta vẫn chưa tìm thấy số nguyên tố Fermat nào khác.

## 10. Ứng dụng của định lý lớn Fermat

**Bài toán.** *Chứng minh rằng $\sqrt[3]{2}$ là một số vô tỷ.*

**Lời giải.** Giả sử số đã cho là hữu tỷ, khi đó nó có biểu diễn như sau:

$$\sqrt[3]{2} = \frac{p}{q},$$

trong đó $p, q$ là các số tự nhiên nguyên tố cùng nhau. Biến đổi đẳng thức trên thành:

$$p^3 = 2q^3 = q^3 + q^3.$$

Theo kết quả của định lý lớn Fermat, phương trình cuối không có nghiệm nguyên dương. Vậy điều giả sử của chúng ta là sai. Tức là $\sqrt[3]{2}$ là số vô tỷ.

## Tài liệu tham khảo

1. Simon Singh, *Định lý cuối cùng của Fermat* (Phạm Văn Thiều, Phạm Việt Hưng dịch), NXB Trẻ, 2005.
2. Amir D. Aczel, *Câu chuyện hấp dẫn về bài toán Fermat* (Trần Văn Nhung, Đỗ Trung Hậu, Nguyễn Kim Chi dịch), NXB Giáo dục, 2001.
3. MacTutor History of Mathematics Archive: `http://www-history.mcs.st-and.ac.uk/HistTopics/Fermat's_last_theorem.html`.
4. Nguyễn Duy Thuận, *Đại số tuyến tính*, NXB Đại học Sư phạm, 2004.
5. Nguyễn Hữu Hoan, *Lý thuyết số*, NXB Đại học Sư phạm, 2003.
6. Kenneth H. Rosen, *Elementary Number Theory and its Applications*, AT&T, 1993.
7. Time: `http://time.com/4263916/andrew-wiles-abel-prize-fermat-theorem/`.
