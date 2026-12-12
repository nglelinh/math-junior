---
layout: thtt_article
title: "Công thức tính nhanh?"
slug: 10-cong-thuc-tinh-nhanh
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Phụ Hoàng Lân (GV Trường ĐH KHTN, ĐHQG Hà Nội)"
issue: 479
month: "05"
year: 2017
magazine_pages: "27–28"
pages: [29, 30]
lang: vi
permalink: /thtt/479/10-cong-thuc-tinh-nhanh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Có rất nhiều em học sinh với bài toán nào cũng muốn hỏi công thức tính nhanh. Theo tôi có hai vấn đề chính liên quan tới việc này. Thứ nhất, người ta chỉ cố gắng đưa ra công thức cho những ví dụ cơ bản, phổ biến — mà hiểu và làm được chúng thì có thể áp dụng cho nhiều bài khác. Đối với những trường hợp quá cụ thể, ngay việc nhớ điều kiện giả thiết để có thể áp dụng công thức "tính nhanh" (nếu có) đã là rất khó. Và bài nào cũng công thức thì có hàng nghìn công thức để nhớ. Bình thường ở nhà không áp lực gì đã không thể nhớ được, vào phòng thi áp lực như thế thì nhớ bằng cách nào? Thứ hai, hiện nay có không ít tài liệu trôi nổi viết theo kiểu: *"Đây công thức cho ví dụ này đây. Cứ thế bấm máy là ra nhé"*. Theo tôi, học sinh khó có thể học được gì từ những tài liệu đó vì chúng rất nửa vời. Đấy không phải là làm một bài toán theo kiểu trắc nghiệm. Đấy là tự luận nhưng lại giấu đi hoặc không nói được cách lập luận, dẫn dắt sao cho học sinh có thể tự lập công thức và qua đó hiểu được bản chất và thấy nó dễ nhớ, dễ áp dụng hơn.

Dưới đây tôi sẽ trình bày một bài toán bằng hai cách: tự luận và trắc nghiệm. Qua đó hy vọng rằng sẽ truyền tải được một phần quan điểm của tôi về việc nên làm một bài toán trắc nghiệm như thế nào. Đây là một bài toán trong đề thi Hanoi Open Mathematics Contest 2014 (HOMC 2014).

**Bài toán.** *Cho một mẩu giấy hình chữ nhật với kích thước $15\text{ cm} \times 20\text{ cm}$. Gấp đôi mẩu giấy dọc theo một đường chéo. Tính diện tích phần chung bị phủ bởi hai nửa hình chữ nhật.*

Ta vẽ hình như dưới. Trong đó $F$ là điểm đối xứng của $C$ qua $BD$. Ta cần tính diện tích tam giác $BGD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-22-cong-thuc-tinh-nhanh.svg' | relative_url }}" alt="Gấp đôi mẩu giấy hình chữ nhật ABCD dọc theo đường chéo BD">
  <figcaption>Gấp hình chữ nhật $ABCD$ dọc theo đường chéo $BD$, $F$ đối xứng với $C$ qua $BD$</figcaption>
</figure>

## Cách 1 (Tự luận)

Ta cần tính $DG$. Đặt $DG = x$. Ta có:

$$\begin{cases} \widehat{BAG} = \widehat{DFG} \; (= 90^\circ) \\ AB = FD \; (= 15\text{ cm}) \\ \widehat{ABG} = \widehat{FDG}. \end{cases}$$

Do đó $\triangle BAG = \triangle DFG$ (g.c.g). Vậy $BG = x$. Trong tam giác vuông $BAG$ ta có $BG^2 = BA^2 + AG^2$. Chú ý rằng $AG = 20 - x$. Vậy:

$$x^2 = 15^2 + (20 - x)^2 \Rightarrow x = \frac{625}{40}.$$

Vậy $S_{BGD} = \dfrac{1}{2} \cdot BA \cdot GD = \dfrac{1}{2} \cdot 15 \cdot \dfrac{625}{40} = \dfrac{1875}{16}\text{ (cm}^2\text{)}$.

**Chú ý.** Trong cách chứng minh này, ta phải có nhận xét đầu tiên về hai tam giác bằng nhau và tìm cách chứng minh nó một cách chặt chẽ. Sau đó phải thiết lập được một phương trình liên quan đến số đo của cạnh $DG$ và giải phương trình đó. Các bước đều phải lập luận rõ ràng và lôgic.

## Cách 2 (Trắc nghiệm)

**Phân tích.** Ta cần tính $GD$ hay một cách tương đương là ta cần tính $AG$. Việc tính $AG$ được quy về tính góc $\widehat{ABG} = \alpha$. Nếu đặt $\widehat{CBD} = \beta$, thì ta có $\widehat{FBD} = \beta$ theo cách gấp. Vậy $\alpha = 90^\circ - 2\beta$ và $\beta$ thì được xác định bởi $\tan \beta = \dfrac{CD}{BC} = \dfrac{15}{20}$.

**Cách làm.** Phân tích dài như vậy, nhưng để ra đáp số, ta có thể bấm máy rất nhanh theo hướng như sau:

$$\alpha = 90^\circ - 2\tan^{-1}\left(\frac{15}{20}\right), \quad AG = AB \cdot \tan\alpha = 15 \cdot \tan\alpha, \quad GD = 20 - AG = 20 - 15 \cdot \tan\alpha.$$

Vậy $S_{BGD} = \dfrac{1}{2} \cdot BA \cdot GD = \dfrac{1875}{16}\text{ (cm}^2\text{)}$.

**Thực hiện bấm máy tính như sau:**
1. Bật máy tính. Máy mặc định ở chế độ DEG.
2. Bấm $90^\circ - 2 \times [\text{SHIFT}][\tan]\dfrac{15}{20}$.
3. Bấm $20 - 15 \times \tan(\text{Ans})$.
4. Bấm $\dfrac{1}{2} \times 15 \times \text{Ans}$.

**Chú ý.** Ở hình thức trắc nghiệm này ta cũng phải phân tích là cần tính cái gì và quy về tính cái gì. Tuy nhiên, ở đây ta không phải chỉ ra cụ thể góc $\alpha$ chính xác bằng bao nhiêu và $\tan\alpha$ có biểu diễn chính xác là như thế nào. Với sự trợ giúp của máy tính, ta có thể bấm máy liên tiếp và tính được chính xác đáp số cuối cùng mà không phải quan tâm đến các bước trung gian. Nếu dùng tự luận và đi theo hướng của cách 2 thì việc có giá trị gần đúng của $\alpha$ không dễ để chứng minh $\tan\alpha = \dfrac{7}{24}$ và từ đó có thể dẫn đến đáp số cuối cùng. Cụ thể hơn ta có thể lại phải dùng thêm một số công thức lượng giác. Và những công thức này chỉ cho ra kết quả "đẹp" trong một số trường hợp đặc biệt. Ví dụ từ $\alpha = 90^\circ - 2\beta$ và $\tan\beta = \dfrac{15}{20}$ ta có thể chứng minh được $\tan\alpha = \dfrac{7}{24}$. Nếu thay đổi một chút, chẳng hạn như $\alpha = 80^\circ - 5\beta$, thì việc này không dễ như trước nữa. Tuy nhiên, điều đó không gây ra khó khăn gì đối với hình thức trắc nghiệm (trong trường hợp được sử dụng máy tính).

**Công thức "nhanh" trong trường hợp tổng quát:**

Nếu thay $AB = 15$ và $BC = 20$ bởi $AB = a$ và $BC = b$ thì ta có công thức tính "nhanh" cho diện tích phần bị phủ trong trường hợp tổng quát như sau:

$$S = \frac{1}{2} \cdot a \cdot \left[b - a \cdot \tan\left(90^\circ - 2\tan^{-1}\left(\frac{a}{b}\right)\right)\right].$$

Đây là công thức tính trong trường hợp tổng quát. Nhưng ai mà nhớ được nhỉ? Và nhớ để làm gì cho vô vàn những ví dụ riêng lẻ như thế này.

**Chú ý.** Bài này có thêm ít nhất 2 cách giải nữa. Một cách hoàn toàn hình học (kẻ thêm đường phụ, ...) và một cách sử dụng phương pháp tọa độ trong mặt phẳng. Tôi đã viết và bình luận về hai cách giải này trên 2 số Tạp chí Toán học và Tuổi trẻ, mục *Học tiếng Anh qua các bài toán*.
