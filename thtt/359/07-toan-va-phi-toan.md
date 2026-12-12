---
layout: thtt_article
title: "Toán và phi toán"
slug: "07-toan-va-phi-toan"
section: "Diễn đàn dạy – học toán"
author: "Nguyễn Cảnh Toàn"
issue: 359
month: "05"
year: 2007
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/359/07-toan-va-phi-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Những lĩnh vực hoạt động của con người không dùng đến bất cứ khái niệm, định lí, công thức toán học nào sẽ gọi là những lĩnh vực phi toán. Nhưng giữa "toán" và "phi toán" vẫn có những mối quan hệ về cách tư duy, về ý chí và cảm xúc nảy sinh trong quá trình hoạt động. Sự tác động qua lại giữa "toán" và "phi toán" giúp cho đôi bên đều được nâng lên. Xin nêu ra đây vài ví dụ.

Có hàng tỉ học sinh từ xưa đến nay biết định lí về đường trung bình trong một tam giác và họ biết dùng định lí đó để chứng minh nhiều định lí khác. Nhưng rất hiếm học sinh biết mở rộng định lí đó vì ở họ thiếu tư duy biện chứng. Họ không biết dùng luật phủ định của phủ định để mở rộng định lí đó.

**Phủ định lần thứ nhất.** Phủ định tam giác $ABC$ (h. 1) bằng cách coi nó là một tứ giác $ABCA'$ (h. 2), trong đó đỉnh thứ tư $A'$ trùng với $A$. Tuy vẫn như cũ nhưng đã có mầm mống của cái mới: Ở hình 1 chỉ có một đoạn $DE$; còn ở hình 2 có đến bốn đoạn $DE, D'E', DE', D'E$. Cái mới đó như một cái bào thai, chưa rõ hình hài.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/toan-phi-toan-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường trung bình ED trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/toan-phi-toan-hinh-2.svg' | relative_url }}" alt="Hình 2 — Coi tam giác ABC là tứ giác suy biến ABCA' với A' trùng A">
  <figcaption>Hình 2</figcaption>
</figure>

**Phủ định lần thứ hai.** Để cái bào thai bộc lộ rõ hình hài, ta phủ định tính chất "có hai đỉnh trùng nhau" của tứ giác $ABCA'$ bằng cách cho $A'$ rời khỏi $A$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/toan-phi-toan-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tứ điểm ABCA' với ba đường trung bình DE', D'E, GH">
  <figcaption>Hình 3</figcaption>
</figure>

Bây giờ thì cái thai đã rõ hình hài. Đó là hai cạnh $DE, D'E'$ và hai đường chéo $DE'$ và $D'E$ của hình bình hành $DD'E'E$. Và ta liên tưởng ngay đến định lí quen biết: *Trong một hình bình hành, tổng bình phương của bốn cạnh bằng tổng bình phương của hai đường chéo:*

$$DE'^2 + D'E^2 = DE^2 + DD'^2 + D'E'^2 + EE'^2 \qquad (*).$$

Đến đây, ta thấy ra một sự bất công: Tại sao không xét đến trung điểm $G, H$ của hai cạnh đối diện $AA'$ và $BC$? Thế là ta lại có thêm hai hình bình hành nữa $EGD'H$ và $DGE'H$ với hai đẳng thức tương tự như (1). Để viết cho gọn, ta đặt $DE' = x$, $D'E = y$, $GH = z$, $AA' = a$, $A'C = b$, $CB = c$, $BA = d$, $AC = e$, $A'B = f$. Thế thì đẳng thức $(*)$ là:

$$x^2 + y^2 = \left(\frac{c}{2}\right)^2 + \left(\frac{a}{2}\right)^2 + \left(\frac{c}{2}\right)^2 + \left(\frac{a}{2}\right)^2 = \frac{a^2 + c^2}{2} \qquad (1).$$

Tương tự:

$$y^2 + z^2 = \frac{e^2 + f^2}{2} \qquad (2),$$

$$z^2 + x^2 = \frac{b^2 + d^2}{2} \qquad (3).$$

Cộng theo vế (1), (2), (3) ta có:

$$4(x^2 + y^2 + z^2) = a^2 + b^2 + c^2 + d^2 + e^2 + f^2 \qquad (4).$$

Từ (4), ta có định lí sau đây:

**Định lí 1.** *Trong một tứ điểm (hình tạo bởi bốn điểm và sáu đường thẳng nối chúng đôi một), tổng bình phương sáu cạnh bằng bốn lần tổng bình phương của ba đường trung bình (đường nối trung điểm của hai cạnh đối diện).*

Giải hệ phương trình (1), (2), (3) thì được:

$$x^2 = \frac{a^2 + b^2 + c^2 + d^2 - e^2 - f^2}{4} \qquad (5),$$

$$y^2 = \frac{a^2 + c^2 + e^2 + f^2 - b^2 - d^2}{4} \qquad (6),$$

$$z^2 = \frac{b^2 + d^2 + e^2 + f^2 - a^2 - c^2}{4} \qquad (7).$$

Cả (5), (6), (7) đều có thể phát biểu như sau:

**Định lí 2.** *Trong một tứ điểm, tổng bình phương của bốn cạnh (gồm hai đôi đối diện) bằng tổng bình phương hai cạnh còn lại cộng thêm $4$ lần bình phương đường trung bình tương ứng.*

Như vậy, nhờ luật phủ định trong triết học duy vật biện chứng (DVBC), từ định lí về đường trung bình trong tam giác, tự mình có thể đi đến hai định lí 1 và 2 mở rộng định lí đó ra cho một tứ điểm bất kì.

Nếu cho một cạnh bằng không, ví dụ cho $a = 0$ (kéo theo $d - e = 0, b - f = 0$) thì (5) cho ta $x^2 = \dfrac{c^2}{4}$ hay $x = \dfrac{c}{2}$ và ta được lại định lí về đường trung bình trong tam giác. Còn (7) lúc đó cho ta $z^2 = \dfrac{2(b^2 + d^2) - c^2}{4}$ và ta được công thức về đường trung tuyến trong một tam giác. Đường trung bình và trung tuyến tưởng là khác nhau, chả có bà con gì, hóa ra lại là hai anh em ruột có cùng một mẹ là định lí 2. Thật là biện chứng.

Ta còn gặp quy luật phủ định của phủ định ở ngoài toán học. Chẳng hạn muốn học một cách sáng tạo thì cũng phải tuân theo luật đó. Bước đầu, có thầy dạy cho mà học biến thành "tự học". Càng tự học, tư duy độc lập càng phát triển rồi đến một lúc nào đó sẽ có tư duy phê phán, rồi tư duy sáng tạo. Đến lúc này thì "tự học" bị phủ định và đột biến thành "nghiên cứu khoa học".

Như vậy, tư duy biện chứng thuộc lĩnh vực phi toán lại là một sợi dây nối "toán" và "phi toán".

Tư duy hình tượng lại là một sợi dây khác nối toán và phi toán. Đọc *Tây du kí* ta rất phục tác giả đã giàu trí tưởng tượng mà bịa ra 81 nạn và 72 phép biến hóa của Tề thiên đại thánh. Người làm toán có thể học ở đó không chỉ một trí tưởng tượng dồi dào, mà còn là một trí tưởng tượng hướng đích. Tại sao Tôn hành giả lúc này thì biến thành cô gái, lúc khác lại biến thành cụ già? Đó đều là tùy cơ ứng biến sao cho đạt được mục đích. Nhà toán học cũng vậy, phải có một trí tưởng tượng dồi dào lắm mới tưởng tượng ra đủ thứ phép biến đổi, mỗi lần như vậy không thể vu vơ mà đều có hướng đích. Tôn hành giả khi không hàng được yêu quái thì ông ta lại phóc lên trời để cầu cứu. Nhà toán học cũng vậy, bị bí trong không gian này lại chạy đến không gian mở rộng, ví dụ như bí không giải được phương trình bậc ba với số thực thì đã giải được nhờ có số phức. Một lí thuyết toán học có quá trình ra đời đại khái như sau: Nó hình thành đầu tiên trong trí tưởng tượng của tác giả. Ông ta có thể sơ bộ kiến thiết ra một mô hình của lí thuyết đó rồi đem thử. Nếu thử mà thấy vấp ở đâu thì tập trung vào đó mà sửa. Cứ sửa như vậy, dần dần sẽ hình thành một lí thuyết phi mâu thuẫn.

Trong việc dạy Toán hiện nay ở nước ta, kể cả ở các lớp chuyên Toán, ta mới dạy cho học sinh một toán học đã hình thành xong, chứ không phải một toán học đương phát triển. Ngay thi Toán Quốc tế, các bài ra cũng là những vấn đề toán học đã có lời giải (nằm trong đáp án của tác giả) nhưng đem giấu đi và yêu cầu học sinh tìm. Việc tìm tòi này có thể ví với việc một con chim có thể nhảy nhót, múa may, hót líu lo trong một cái lồng. Lồng đó chính là vấn đề khoa học đã được người ra bài chọn rồi giấu lời giải.

Chúng ta phải đổi mới cách dạy, cách học toán để đào tạo ra được những con chim phá lồng mà ra rồi còn biết định hướng mà bay đến những chân trời mới.

Ngày nay, đã có một khoa học gọi là sáng tạo học (*creatology*) dạy cho người ta sáng tạo trong mọi lĩnh vực khoa học. Cơ sở triết học của sáng tạo học là triết học DVBC. Sáng tạo thực chất là cách vận dụng triết học DVBC vào từng lĩnh vực cụ thể. Chẳng hạn, vận dụng vào kĩ thuật thì ba quy luật cơ bản của triết học DVBC (trong đó có quy luật phủ định của phủ định) đã được cụ thể hóa thành 40 nguyên tắc cần theo để có được một sáng tạo kĩ thuật, ví dụ như nguyên tắc phân nhỏ (để làm cho đối tượng trở thành tháo lắp được và tiết kiệm không gian) hay nguyên tắc phản đối xứng (như trong việc sáng tạo ra cái cam để đóng mở xilanh của một máy nổ). Từ hàng triệu sáng tạo kĩ thuật mà rút ra được 40 nguyên tắc thì 40 nguyên tắc đó thực sự là một cái la bàn để dùng trên đại dương mênh mông các sáng tạo kĩ thuật.
