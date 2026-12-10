---
layout: thtt_article
title: "Nhân câu hỏi hình học trong đề thi toán khối A kỳ tuyển sinh đại học 1984 – 1985"
slug: "06-nhan-cau-hoi-hinh-hoc-tuyen-sinh-dh-1984-1985"
section: "Trao đổi với bạn đọc"
author: "Tạ Văn Đĩnh"
issue: 142
month: "3–4"
year: 1985
magazine_pages: "13–14"
lang: vi
permalink: /thtt/142/06-nhan-cau-hoi-hinh-hoc-tuyen-sinh-dh-1984-1985/
---

Qua những bài tôi gặp trong dịp chấm thi tuyển sinh môn toán tôi có một vài nhận xét muốn trao đổi với các bạn trẻ yêu toán.

Trước hết, xin trích ra đây phần đầu bài có liên quan:

«*Cho một hình tứ diện $ABCD$ trong đó $BC = a$, $AB = AC = b$, $DB = DC = c$, $\alpha$ là góc phẳng nhị diện có cạnh là $BC$ ($\alpha < \pi/2$).*

*Câu hỏi 1 — Chứng minh rằng $AD \perp BC$. Với điều kiện nào đối với $b, c$ đường thẳng nối điểm giữa $I$ của $BC$ với điểm giữa $J$ của $AD$ là đường vuông góc chung (sau này sẽ viết tắt là «đvgc») của $BC$ và $AD$*.»

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-06-tu-dien.svg' | relative_url }}" alt="Hình tứ diện ABCD có BC = a, AB = AC = b, DB = DC = c và đường vuông góc chung IJ">
  <figcaption>Hình tứ diện $ABCD$ trong đề thi tuyển sinh đại học khối A năm 1984 – 1985</figcaption>
</figure>

Tôi xem như các bạn đã chứng minh được $AD \perp BC$ và trong quá trình đó chứng minh được $BC \perp \text{mặt phẳng } (ADI)$ và do đó $BC \perp IJ$.

Bây giờ xét tiếp câu hỏi 1. Các bài giải thường làm theo một trong hai cách sau:

*Cách thứ nhất:* Vì đã có $IJ \perp BC$ nên muốn $IJ$ là đvgc của $BC$ và $AD$ thì chỉ cần $IJ \perp AD$ nữa. Lúc đó tam giác $IAD$ có $IJ$ vừa là trung tuyến vừa là đường cao nên là tam giác cân và do đó $IA = ID$. Sau đó hai tam giác $AIB$ và $DIB$ vuông ở $I$, lại có $IB$ chung và $IA = ID$ nên chúng bằng nhau. Do đó $AB = DB$ hay $b = c$.

Tới đây có bài dừng lại, có bài viết thêm: Vậy $IJ$ là đvgc của $BC$ và $AD$ khi $b = c$.

*Cách thứ hai:* Trước hết nhận xét: Khi $b = c$ thì $IJ$ là đvgc của $BC$ và $AD$ rồi chứng minh. Giả sử $b = c$ thì $AB = DB$, suy ra hai tam giác vuông $AIB$ và $DIB$ bằng nhau (vì có cạnh huyền bằng nhau và $IB$ chung), do đó $IA = ID$, suy ra tam giác $AID$ cân. Vậy trung tuyến $IJ$ cũng là đường cao, nghĩa là $IJ \perp AD$. Kết hợp với điều đã chứng minh ở trên $IJ \perp BC$ ta suy ra $IJ$ là đvgc $BC$ và $AD$.

Vậy làm theo cách nào là đúng?

Bây giờ đã xong kỳ thi. Bình tĩnh một chút các bạn sẽ thấy rằng:

a) Làm theo cách thứ nhất tức là chứng minh được rằng nếu $IJ$ là đvgc của $BC$ và $AD$ thì $b = c$, tức là mới chứng minh được *điều kiện ắt có* để $IJ$ là đvgc của $BC$ và $AD$ là $b = c$ mà chưa hề đả động đến mệnh đề «Khi $b = c$ thì $IJ$ là đvgc của $BC$ và $AD$». Cho nên chưa đủ.

b) Làm theo cách thứ hai tức là chứng minh được rằng nếu $b = c$ thì $IJ$ là đvgc của $BC$ và $AD$, tức là tìm được *một điều kiện đủ* để $IJ$ là đvgc của $BC$ và $AD$. Dừng lại ở đây cũng chưa đủ vì chưa thể biết rằng ngoài điều kiện $b = c$ ra có còn điều kiện nào khác về $b, c$ làm cho $IJ$ là đvgc của $BC$ và $AD$ nữa không.

Vậy phải làm cả hai cách, và nên làm cách thứ nhất trước để xác định *điều kiện ắt có* để $IJ$ là đvgc của $BC$ và $AD$ là $b = c$, rồi cách thứ hai chứng minh tiếp rằng chính $b = c$ cũng là *điều kiện đủ* để $IJ$ là đvgc của $BC$ và $AD$. Làm như vậy tức là chứng minh rằng điều kiện *ắt có và đủ* để $IJ$ là đvgc của $BC$ và $AD$ là $b = c$, tức là $b = c$ là điều kiện đủ để $IJ$ là đvgc của $BC$ và $AD$ và ngoài điều kiện $b = c$ ra *không còn* điều kiện nào khác về $b, c$ làm cho $IJ$ là đvgc của $BC$ và $AD$ nữa.

Tại sao lại phải lôi thôi như vậy? Phân tích trên đã chứng tỏ điều đó. Tuy nhiên, tôi muốn đề nghị các bạn suy nghĩ thêm về hai thí dụ sau:

*Thí dụ 1.* Hãy tìm điều kiện để hai tam giác có diện tích bằng nhau. Nếu trả lời: «Hai tam giác bằng nhau thì có diện tích bằng nhau», rõ ràng là còn để sót rất nhiều trường hợp hai tam giác có diện tích bằng nhau.

*Thí dụ 2.* Tìm điều kiện để một đường thẳng vuông góc với một mặt phẳng. Hiển nhiên là muốn đường thẳng $D$ vuông góc với mặt phẳng $(P)$ thì $D$ phải vuông góc với ít nhất một đường thẳng của mặt phẳng $(P)$. Nếu từ đó ta kết luận rằng điều kiện để một đường thẳng vuông góc với một mặt phẳng là nó vuông góc với ít nhất một đường thẳng của mặt phẳng thì rõ ràng không đúng.

Tóm lại câu hỏi «Tìm *điều kiện* về $b$ và $c$ để $IJ$ là đvgc của $BC$ và $AD$» các bạn phải hiểu nó có nghĩa là: Tìm điều kiện về $b$ và $c$ cần và đủ để $IJ$ là đvgc của $BC$ và $AD$. Khi làm nếu các bạn chỉ tìm ra *một* điều kiện đủ thì cũng chưa xong mà phải làm thế nào tìm được *hết* các điều kiện đủ. Vậy ta rút ra nhận xét sau: Câu hỏi «*Tìm điều kiện về ... để ...*» thực chất là một câu hỏi về điều kiện ắt có và đủ.

Cũng có nhận xét tương tự đối với *câu hỏi 3* tiếp sau của bài hình học: «*Giả sử $b = c = a\sqrt{3}/2$. Tính góc $\alpha$ để hình cầu đường kính $IJ$ tiếp xúc với đường thẳng $CD$*». Đây cũng là một câu hỏi về điều kiện ắt có và đủ. Nhưng thường tôi chỉ thấy các bài làm phần ắt có: xem như hình cầu đường kính $IJ$ đã tiếp xúc với $CD$ rồi từ đó tính được $\sin(\alpha/2) = (\sqrt{3} - 1)/\sqrt{2}$. Trong số những bài tôi chấm tôi chưa thấy bài nào xuất phát từ giả thiết $\sin(\alpha/2)$ có giá trị như vậy rồi chứng minh rằng hình cầu đường kính $IJ$ tiếp xúc với $CD$. Xin nói nhỏ thêm: nếu làm việc đó thì các bạn còn phát hiện ra rằng hình cầu nói trên không chỉ tiếp xúc với $CD$ mà còn tiếp xúc với $BD, CA, BA$ và hiển nhiên hình cầu này tiếp xúc với $AD$ và $BC$, nghĩa là nó tiếp xúc với cả sáu cạnh của tứ diện $ABCD$.

Các bạn *cần đọc kỹ câu hỏi* trước khi làm để hiểu thật rõ nội dung của câu hỏi.
