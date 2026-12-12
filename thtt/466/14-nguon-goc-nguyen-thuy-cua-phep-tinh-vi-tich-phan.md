---
layout: thtt_article
title: "Nguồn gốc nguyên thủy của phép tính vi - tích phân"
slug: 14-nguon-goc-nguyen-thuy-cua-phep-tinh-vi-tich-phan
section: "Lịch sử Toán học"
author: "Lê Quốc Hán (GV Khoa Toán ĐH Vinh, Sưu tầm và biên soạn)"
issue: 466
month: "04"
year: 2016
magazine_pages: "35–36, tiếp tr. 37"
pages: [37, 38, 39]
lang: vi
permalink: /thtt/466/14-nguon-goc-nguyen-thuy-cua-phep-tinh-vi-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Việc phát minh ra phép tính vi - tích phân được xem là thành tựu toán học vĩ đại nhất của thế kỷ XVII. Thành tựu này cơ bản đã kết thúc giai đoạn lịch sử toán học sơ cấp để bước sang một kỷ nguyên mới - kỷ nguyên toán học cao cấp. Phát minh vĩ đại trên gắn liền với tên tuổi của hai nhà toán học thiên tài: *Isaac Newton* (1642 - 1727) và *Gottfried Wilhelm Leibniz* (1646 - 1716), nhưng thực ra ý tưởng về nó đã được hình thành hơn hai nghìn năm trước và đã trải qua bao thăng trầm lịch sử để thăng hoa được vào thời đại văn hóa phục hưng của loài người. Trong lần nói chuyện với các sinh viên và giảng viên Trường Đại học Vinh (15/12/2015), Giáo sư *Ngô Bảo Châu* đã nhấn mạnh rằng, cái quan trọng nhất viết nên những trang chói lọi của lịch sử toán học là những ý tưởng độc đáo của các nhà toán học. Trong bài báo này, tôi xin điểm qua những *ý tưởng nguyên thủy* dẫn tới việc phát minh ra phép tính vi - tích phân.

## I. Phương pháp vét kiệt của Eudoxus

Một trong những đóng góp quan trọng sớm nhất cho bài toán cầu phương hình tròn thuộc về nhà bác học Hy Lạp cổ đại *Antiphon* (khoảng 430 năm TCN). Theo ông, bằng cách liên tiếp nhân đôi số cạnh của một đa giác đều nội tiếp một đường tròn thì hiệu số giữa diện tích của hình tròn với diện tích của đa giác cuối cùng sẽ bị vét kiệt. Lập luận này vừa được công bố đã bị phê phán quyết liệt, vì bị xem là vi phạm vào nguyên lý các đại lượng là chia được vô giới hạn, rằng quá trình của *Antiphon* không bao giờ sử dụng được cho tới khi đa giác cuối cùng lấp đầy hình tròn đã cho!

Tuy nhiên, *Eudoxus* (khoảng 370 năm TCN) lại dựa trên ý tưởng của *Antiphon* để đưa ra *phương pháp vét kiệt*, được xem là một phát minh độc đáo của người Hy Lạp cổ đại. Phương pháp vét kiệt thừa nhận tính chia hết vô hạn của độ lớn và dựa trên mệnh đề cơ bản sau đây: *"Nếu từ bất kỳ một đại lượng nào bỏ đi một phần không nhỏ hơn một nửa của nó, rồi từ chỗ còn lại bỏ đi một phần khác không nhỏ hơn một nửa của nó, vân vân thì cuối cùng sẽ còn lại một đại lượng nhỏ hơn bất kỳ đại lượng nào được ấn định cùng loại"*.

Ta hãy sử dụng phương pháp vét kiệt để giải bài toán sau:

**Bài toán 1.** *Giả sử $S_1, S_2$ là diện tích của hai hình tròn có đường kính tương ứng là $d_1, d_2$. Chứng minh rằng $S_1 : S_2 = d_1^2 : d_2^2$.*

Trước hết, theo mệnh đề cơ bản, ta chứng minh rằng hiệu diện tích giữa một hình tròn và một đa giác đều nội tiếp hình tròn đó nhỏ bao nhiêu cũng được. Gọi $AB$ là cạnh của một đa giác đều nội tiếp hình tròn và $M$ là trung điểm của cung nhỏ $\widehat{AB}$ (h.1).

Vì $S_{ABM} = \dfrac{1}{2}S_{\text{hcn } ARSB}$ nên $S_{ABM} > \dfrac{1}{2}S_{\text{hvp } AMB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-14-1-vet-kiet.svg' | relative_url }}" alt="Hình 1 — Phương pháp vét kiệt của Eudoxus">
  <figcaption>Hình 1</figcaption>
</figure>

Suy ra, bằng cách tăng gấp đôi số cạnh của đa giác đều nội tiếp ta sẽ làm tăng diện tích của đa giác hơn một nửa hiệu diện tích giữa hình tròn và đa giác. Do đó với số lần tăng gấp đôi số cạnh đủ lớn thì ta có thể làm cho hiệu diện tích giữa hình tròn và đa giác nhỏ hơn bất kỳ một diện tích nào đã được ấn định.

Trở về bài toán đã cho. Giả thiết phản chứng rằng $S_1 : S_2 > d_1^2 : d_2^2$. Theo chứng minh trên, ta có thể nội tiếp đường tròn có diện tích $S_1$ một đa giác đều có diện tích $P_1 < S_1$ để cho $P_1 : S_2 = d_1^2 : d_2^2$. Gọi $P_2$ là một đa giác đều nội tiếp đường tròn có diện tích $S_2$ và đồng dạng với đa giác đều có diện tích $P_1$. Theo một định lý đã biết về đa giác đồng dạng ta có $P_1 : P_2 = d_1^2 : d_2^2$. Từ đó $P_1 : S_2 = P_1 : P_2$, suy ra $S_2 = P_2$, là điều không thể xảy ra. Lập luận tương tự, ta thấy không thể có $S_1 : S_2 < d_1^2 : d_2^2$. Từ đó suy ra $S_1 : S_2 = d_1^2 : d_2^2$.

Từ *Bài toán 1* trực tiếp suy ra diện tích $S$ của một hình tròn đường kính $d$ là $S = kd^2$ với $k$ là hằng số cho mọi hình tròn. Về sau người ta xác định được $k = \dfrac{\pi}{4}$.

Trong số các nhà toán học Hy Lạp cổ đại thì *Archimedes* (286 - 212 TCN) là người có những ứng dụng đẹp nhất về phương pháp vét kiệt và ông trở thành người đầu tiên tiệm cận với phép tính vi - tích phân hiện nay. Sau đây là lời giải của ông về cách tính diện tích (cầu phương) một phần của parabol.

**Bài toán 2.** *Cho trước một phần parabol với dây trương cung $AB$. Đường thẳng đi qua trung điểm $L$ của $AB$ và song song với trục của parabol cắt $\widehat{AB}$ tại $C$ (h.2). So sánh diện tích phần parabol đó với diện tích tam giác $ABC$.*

Gọi $M$ và $N$ lần lượt là trung điểm của $AC$ và $BC$. Các đường thẳng kẻ từ $M$ và $N$ song song với $CL$ cắt $\widehat{AB}$ tương ứng tại $D$ và $E$. *Archimedes* đã chỉ ra rằng $S_{CDA} + S_{CEB} = \dfrac{S_{ACB}}{4}$. Bằng cách lặp lại ý tưởng này suy ra diện tích của phần parabol đã cho bằng

$$S_{ABC} + \frac{1}{4}S_{ABC} + \frac{1}{4^2}S_{ABC} + \frac{1}{4^3}S_{ABC} + \dots = \left(1 + \frac{1}{4} + \frac{1}{4^2} + \frac{1}{4^3} + \dots\right)S_{ABC} = \frac{4}{3}S_{ABC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-14-2-parabol.svg' | relative_url }}" alt="Hình 2 — Cầu phương một phần parabol của Archimedes">
  <figcaption>Hình 2</figcaption>
</figure>

Ở đây ta đã làm gọn bằng cách lấy giới hạn tổng của một cấp số nhân; còn *Archimedes* thì sử dụng cùng công cụ hai lần *đưa đến vô lý* của phương pháp vét kiệt. Trong các công trình của mình về một số diện tích và thể tích, *Archimedes* đã đạt tới những kết quả tương đương của một số tích phân xác định trong các sách giáo khoa về phép tính vi - tích phân hiện lưu hành.

## II. Phương pháp cân bằng của Archimedes

Phương pháp vét kiệt là một công cụ tốt để chứng minh một công thức khi đã biết kết quả, nhưng lại khó khám phá ra các kết quả. Để khắc phục điều đó, *Archimedes* đã đưa ra *phương pháp cân bằng*. Nó được tìm thấy trong một bản sao luận văn của *Archimedes* gửi *Eratosthenes* (khoảng 230 năm TCN).

Tư tưởng chính của phương pháp này là: để tìm một diện tích hoặc một thể tích thì cắt nó thành một số rất lớn các giải phẳng mỏng song song hoặc các lớp mỏng song song và tưởng tượng treo chúng ở một đầu tâm đã được xác định.

**Bài toán 3.** *Tính thể tích hình cầu biết bán kính của nó bằng $r$.*

Đặt hình cầu đã cho cùng đường kính cực của nó dọc theo một cực nằm ngang $x'x$ với cực bắc $N$ tại gốc (h.3). Dựng một hình trụ và một hình nón tròn xoay bằng cách cho quay hình chữ nhật $NABS$ quanh trục $x'x$. Bây giờ cắt từ ba hình khối đó những lát cắt thẳng đứng (thừa nhận rằng chúng đều là những hình trụ dẹt) cách $N$ một khoảng bằng $x$ và có chiều dày là $\Delta x$. Theo kết quả *Bài toán 2*, thể tích của các lát cắt này xấp xỉ bằng: hình cầu $V = \pi x(2r - x)\Delta x$; hình trụ $V_1 = \pi r^2\Delta x$; hình nón $V_2 = \pi x^2\Delta x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-14-3-archimedes.svg' | relative_url }}" alt="Hình 3 — Phương pháp cân bằng của Archimedes tính thể tích hình cầu">
  <figcaption>Hình 3</figcaption>
</figure>

Ta treo các lát cắt ở hình cầu và hình nón tại $T$ trong đó $TN = 2r$. Moment hợp của chúng quanh $N$ là $\left[\pi x(2r - x)\Delta x + \pi x^2\Delta x\right] \cdot 2r = 4\pi r^2 x\Delta x$ (moment của một thể tích vật thể quanh một điểm là tích của thể tích đó với khoảng cách vuông góc từ điểm ấy tới đường thẳng đứng đi qua trọng tâm vật thể đã cho). Kết quả này bằng bốn lần moment của lát cắt từ hình trụ mà ta để nguyên vị. Cộng một số đủ lớn các lát cắt này ta được $2r(V + V_2) = 4r \cdot V_1$.

Từ đó $2r\left(V + \dfrac{8\pi r^3}{3}\right) = 8\pi r^4$. Suy ra $V = \dfrac{4\pi r^3}{3}$.

Đây là lời giải của *Archimedes* trong *method*. Tuy nhiên bản thân ông không yên tâm với lời giải đó và đã sử dụng phương pháp vét kiệt để đưa ra một phép chứng minh chặt chẽ.

Trong phương pháp cân bằng, ta nhìn thấy sự đẹp đẽ của ý tưởng về một độ lớn thể tích có thể xem là hợp bởi một số đủ lớn các bộ phận nguyên tử. Rõ ràng so với phương pháp hiện đại về giới hạn thì phương pháp cân bằng của *Archimedes* có thể làm cho nó trở thành chặt chẽ và về cơ bản giống như phép tính tích phân hiện nay.

## III. Những bước khởi đầu của phép tính tích phân ở Tây Âu

Đến giữa thế kỷ XVI, các công trình của *Archimedes* mới đến được Tây Âu qua bản dịch được *Johann Muller*, thường gọi là *Regiomontanus* (1436 - 1475) ấn hành năm 1540. Nhưng mãi đầu thế kỷ XVII các tư tưởng của *Archimedes* mới được phát triển xa hơn ở lục địa này.

Hai tác giả đầu tiên của thời cận đại đã dùng những phương pháp có thể so sánh với các phương pháp của *Archimedes* là hai kỹ sư *Simon Stevin* (1548 - 1620) và *Luca Valerio* (1552 - 1618). Mỗi người đã cố gắng tránh việc hai lần đưa đến vô lý của phương pháp vét kiệt bằng cách cho qua giới hạn. Chẳng hạn trong một công trình về thủy tĩnh học, *Simon Stevin* đã tìm ra áp lực của chất lỏng lên một đập hình chữ nhật thẳng đứng bằng cách chia đập đó thành những dải mỏng nằm ngang rồi cho quay các giải đó quanh các cạnh bên cho tới khi chúng song song với một mặt phẳng nằm ngang. Đây là phương pháp hiện được trình bày trong các sách giáo khoa sơ cấp về phép tính tích phân.

Nhà thiên văn học vĩ đại *Johann Kepler* (1571 - 1630) là một trong số các nhà khoa học châu Âu sớm phát triển ý tưởng về vô cùng bé liên quan đến phép tính tích phân. Theo ông, mỗi đường tròn có thể xem như một đa giác có vô hạn cạnh. Nếu mỗi cạnh dùng làm đáy của một tam giác có đỉnh tại tâm hình tròn thì hình tròn đó được chia thành vô hạn các tam giác nhỏ có chiều cao xấp xỉ bán kính hình tròn. Vì diện tích mỗi tam giác bằng nửa tích của đáy nhân với chiều cao nên diện tích của hình tròn bằng nửa tích của chu vi đường tròn nhân với bán kính. Tương tự có thể xem hình cầu là hợp vô hạn các hình nón hẹp có chung đỉnh là tâm hình cầu, do đó thể tích hình cầu bằng một phần ba diện tích bề mặt nhân với bán kính. Mặc dù phương pháp suy luận trên không chặt chẽ theo quan điểm toán học thuần túy, nhưng lại đưa đến những kết quả đúng khá đơn giản. Đó là những "suy luận có lý" tiệm cận đến phép tính vi - tích phân theo quan điểm toán học hiện đại.

Nhà toán học Ý *Bonaventura Cavalieri* (1598 - 1629) đã phát triển những ý tưởng của *Johann Kepler* thành nguyên lý mang tên ông: *(1) Nếu hai mẩu phẳng được chứa giữa hai đường thẳng song song và mẩu hai đoạn thẳng trên một đường thẳng bất kỳ song song với hai đường thẳng trên bị chúng cắt có chiều dài bằng nhau thì diện tích của các mẩu phẳng đó bằng nhau; (2) Nếu hai hình khối được chứa giữa hai mặt phẳng song song và hai thiết diện mà chúng cắt trên một mặt phẳng song song với hai mặt phẳng trên có diện tích bằng nhau thì thể tích của hai hình khối đó bằng nhau.*

Nguyên lý Cavalieri là một công cụ có giá trị trong việc tính diện tích hình phẳng và thể tích hình khối. Chẳng hạn trong *Bài toán 3*, xét hình bán cầu ở bên trái có bán kính $r$, hình trụ ở bên phải có bán kính $r$, chiều cao $r$ với một hình nón khoét ra, có đáy là đáy trên của hình trụ và đỉnh là tâm của đáy dưới. Hình bán cầu và hình trụ bị khoét nằm trên cùng mặt phẳng (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-14-4-cavalieri.svg' | relative_url }}" alt="Hình 4 — Nguyên lý Cavalieri tính thể tích hình cầu">
  <figcaption>Hình 4</figcaption>
</figure>

Cắt cả hai hình khối này bằng một mặt phẳng song song với mặt phẳng đáy và cách nó một khoảng $h$. Mặt phẳng này cắt bán cầu theo một thiết diện tròn và khối trụ bị khoét theo một thiết diện hình vành khuyên. Bằng hình học sơ cấp ta tính được mỗi thiết diện đều có diện tích bằng $\pi(r^2 - h^2)$. Theo nguyên lý Cavalieri, hai hình khối đó có thể tích bằng nhau. Do đó thể tích hình cầu $V = 2(V_1 - V_2)$, trong đó $V_1 = \pi r^3$ là thể tích hình trụ và $V_2 = \dfrac{\pi r^3}{3}$ là thể tích hình nón. Từ đó $V = \dfrac{4\pi r^3}{3}$.

Nguyên lý Cavalieri được nhiều nhà toán học sau đó như *Torricelli, Fermat, Pascal, Saint - Vicent, Barrow* áp dụng có hiệu quả trong việc lấy tích phân các hàm $x^n$, $\sin x$, $\sin^2 x$, $x\sin x$, ... Tuy nhiên có không ít những phê phán nghiêm túc xung quanh nguyên lý này. Mãi về sau *Isaac Newton* và *Gottfried Wilhelm Leibniz*, độc lập với nhau xây dựng được một lý thuyết chặt chẽ về phép tính vi - tích phân như trong các giáo trình giải tích chuẩn ngày nay.
