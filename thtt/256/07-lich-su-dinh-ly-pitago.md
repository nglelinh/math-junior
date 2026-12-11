---
layout: thtt_article
title: "Lịch sử định lý Pitago"
slug: "07-lich-su-dinh-ly-pitago"
section: "Chuyên đề toán học"
author: "Ngô Việt Trung"
issue: 256
month: "10"
year: 1998
magazine_pages: "18–19, 24"
pages: "18–19, 24"
lang: vi
permalink: /thtt/256/07-lich-su-dinh-ly-pitago/
---

Chúng ta ai cũng biết Định lý Pitago nói rằng trong một tam giác vuông, tổng các bình phương hai cạnh góc vuông bằng bình phương cạnh huyền.

Định lí này có cách chứng minh đơn giản như sau: Trong tam giác vuông $ABC$ kẻ đường cao $CH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-chung-minh.svg' | relative_url }}" alt="Tam giác vuông ABC với đường cao CH">
  <figcaption>Chứng minh đơn giản định lý Pitago qua tam giác đồng dạng</figcaption>
</figure>

Ta thấy ngay các tam giác $ABC, ACH, CBH$ đồng dạng với nhau. Từ đây suy ra:
$$\frac{AC}{AB} = \frac{AH}{AC}; \qquad \frac{CB}{AB} = \frac{HB}{CB}$$
hay $AC^2 = AH \cdot AB$; $CB^2 = HB \cdot AB$.

Cộng các vế với nhau ta sẽ nhận được:
$$AC^2 + CB^2 = (AH + HB)AB = AB^2.$$

Chứng minh trên thật là dễ. Nhưng để có được cái dễ này ta phải sử dụng đến tính chất hai tam giác đồng dạng có độ dài các cạnh tương ứng tỉ lệ với nhau mà Pitago chắc là chưa biết đến.

Pitago sống ở Hy Lạp và Italia khoảng $500$ năm trước công nguyên (cách thời đại chúng ta gần $2500$ năm). Có thể ví trình độ toán học của Pitago lúc đó như trình độ của một đứa trẻ mới lên $9$ tuổi, mới biết cộng trừ nhân chia. Làm thế nào đứa trẻ đó có thể chứng minh được định lí trên. Các tài liệu để lại không cho chúng ta biết Pitago chứng minh định lí như thế nào. Nhiều người cho rằng ông biết được định lí nhờ các nền văn minh khác. Có một điều chắc chắn là sinh thời Pitago đã đi du lịch qua nhiều vùng khác như Ai Cập và Ba Tư. Có thể ông cũng đã đến Ấn Độ vì thế giới quan của Pitago có nhiều điểm tương đồng với triết lí của người Ấn Độ cổ đại. Thời đó những nơi này có một nền toán học phát triển sớm hơn vùng Hy Lạp.

Các chứng tích lịch sử cho thấy Định lí Pitago được biết đến sớm nhất ở Trung Quốc, sau đó là ở Ấn Độ, rồi mới đến các vùng Ba Tư, Ai Cập, cuối cùng là Hy Lạp. Điều này trùng hợp với vị trí địa lý của các vùng này. Qua đó có thể phỏng đoán rằng Định lí Pitago đã được phát hiện đầu tiên ở Trung Quốc và được truyền bá đến các vùng khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-truyen-ba.svg' | relative_url }}" alt="Sơ đồ truyền bá định lý Pitago từ Trung Quốc sang Ấn Độ, Ba Tư và Hy Lạp">
  <figcaption>Sơ đồ truyền bá Định lý Pitago qua các nền văn minh cổ đại</figcaption>
</figure>

## Định lý Pitago ở Ba Tư cổ đại

Ba Tư là vùng gồm những nước Irak và Iran hiện nay. Người ta đã khai quật được ở vùng này những tấm bảng đất sét có niên đại từ $1900\text{–}1500$ năm trước công nguyên. Một trong những tấm bảng đó có vẽ một hình như hình bên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-ba-tu-bang-dat-set.svg' | relative_url }}" alt="Tấm bảng đất sét Ba Tư cổ đại tính đường chéo hình vuông">
  <figcaption>Tấm bảng đất sét Ba Tư cổ đại (1900–1500 TCN)</figcaption>
</figure>

Người ta đã tốn nhiều công để giải thích các kí hiệu trên đó. Có lẽ điều sau đây là đúng với sự thật:
- số $30$ ở cạnh hình vuông,
- số $1,24510$ ở giữa phía trên,
- số $42,2523$ ở giữa phía dưới.

Nếu tính theo hệ phân số $60$ mà người Ba Tư cổ đại hay dùng ta sẽ nhận được:
$$1,(24)(51)(10) = 1 + \frac{24}{60} + \frac{51}{60^2} + \frac{10}{60^3} \approx 1{,}41421297.$$

Số này xấp xỉ bằng $\sqrt{2} = 1{,}41421356\dots$ Nếu tính độ dài $d$ của đường chéo hình vuông theo Định lí Pitago thì:
$$d^2 = 30^2 + 30^2$$
$$d = \sqrt{2}\,(30) = 1,(24)(51)(10) \times (30) = (42),(25)(35).$$

Một tấm bảng khác chứa đựng bài toán: *Tìm bán kính đường tròn ngoại tiếp một tam giác có các cạnh là $50, 50$ và $60$ với đáp số được viết là $31{,}25$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-ngoai-tiep.svg' | relative_url }}" alt="Đường tròn ngoại tiếp tam giác cân cạnh 50, 50, 60">
  <figcaption>Bài toán tìm bán kính đường tròn ngoại tiếp tam giác cân (50, 50, 60)</figcaption>
</figure>

Có thể giải bài toán này như sau:
$$AD = \sqrt{AB^2 - BD^2} = \sqrt{50^2 - 30^2} = 40.$$
$$OC^2 = CD^2 + (AD - OA)^2 = 30^2 + (40 - OA)^2.$$

Gọi $r$ là bán kính đường tròn. Ta có:
$$r^2 = 30^2 + 40^2 - 80r + r^2 \implies 80r = 2500 \implies r = \frac{2500}{80} = (31),(15) \text{ (theo hệ phân số 60, tức } 31{,}25\text{)}.$$

Như vậy là người Ba Tư cổ đại đã phải biết đến Định lý Pitago trước Pitago $1000$ năm (ít ra cho tam giác vuông cân hay tam giác vuông có tỉ lệ cạnh là $5:4:3$). Tuy nhiên không có những dấu tích gì chứng tỏ người Ba Tư hiểu sâu sắc Định lí Pitago như người Trung Quốc cổ đại cùng thời kì đó.

## Định lý Pitago ở Trung Quốc cổ đại

Ở Trung Quốc, người ta tìm thấy một cuốn sách bằng thẻ tre của thời Xuân Thu Chiến Quốc ($500\text{–}200$ năm trước công nguyên) trong đó Định lí Pitago được nêu lên và chứng minh một cách gián tiếp. Theo truyền thuyết thì cuốn sách này đã có từ thời nhà Ân ($1500\text{–}1000$ năm trước công nguyên) và người ta không rõ tác giả là ai. Cuốn sách này có đưa ra một định lí được gọi là *"định lí các cạnh góc vuông"* như sau:

> "Hãy dựng một hình chữ nhật có các cạnh là $3$ và $4$. Đường chéo sẽ có độ dài là $5$. Trên đường chéo dựng một hình vuông. Trên các cạnh hình vuông dựng các tam giác vuông về phía ngoài để được một hình vuông lớn hơn. Bốn tam giác vuông bên ngoài sẽ hợp thành hai hình chữ nhật. Cắt hai hình chữ nhật này đi sẽ được một phần có diện tích là $25$."

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-trung-quoc.svg' | relative_url }}" alt="Hình cắt ghép chứng minh định lý Pitago của Trung Quốc cổ đại">
  <figcaption>Phương pháp cắt ghép chứng minh Định lý Pitago của người Trung Quốc cổ đại</figcaption>
</figure>

Ta thấy hình vuông lớn có cạnh là $3 + 4$ và do đó có diện tích là $(3 + 4)^2$. Diện tích của từng hình chữ nhật là $3 \cdot 4$. Nếu cắt bốn tam giác vuông bên ngoài ta có hình vuông có cạnh là $5$ và diện tích là $5^2$. Nếu cắt hai hình chữ nhật đi ta có một hình ghép hai hình vuông có cạnh là $3$ và $4$. Như vậy phần còn lại có diện tích là $3^2 + 4^2$. Phiên dịch những lời trên thành các phép tính ta nhận được:
$$5^2 = (3 + 4)^2 - 2(3 \cdot 4) = 3^2 + 4^2.$$

Do người đời xưa chỉ biết đến một độ dài cụ thể nên họ đã chọn tam giác vuông có các cạnh $3, 4, 5$. Tuy nhiên phép chứng minh trên vẫn đúng nếu ta xét một tam giác vuông bất kì:
$$S_{ABCD} - (S_{AEH} + S_{EBF} + S_{FCG} + S_{GDH}) = S_{EFGH} = c^2,$$
$$S_{ABCD} - (S_{HIGD} + S_{LFCG}) = S_{AMIH} + S_{MBFL} = a^2 + b^2.$$

Do $S_{AEH} + S_{EBF} + S_{FCG} + S_{GDH} = S_{HIGD} + S_{LFCG}$ nên:
$$a^2 + b^2 = c^2.$$

Thực tế là người Trung Quốc ở các thế kỉ sau đã chứng minh Định lí Pitago như trên. Do chưa biết đến việc dùng các kí hiệu để mô tả và làm tính với các con số không cụ thể (như các cạnh của một tam giác), họ đã dựa vào quy luật trực quan sau đây: *Diện tích của một hình sẽ không thay đổi nếu ta cắt nó ra làm nhiều bộ phận rồi ghép lại theo một cách khác.* Người Trung Quốc cổ đại có một sự hiểu biết sâu sắc về Định lí Pitago. Điều này được thể hiện qua việc họ đã áp dụng định lí này để giải nhiều bài toán cụ thể trong cuộc sống. Một cuốn sách khác từ đầu thời nhà Hán ($200$ năm trước công nguyên) có nêu hai bài toán sau kèm với đáp số.

### Bài toán 1
Trên đỉnh một cái cây có treo một sợi dây thòng xuống đến đất còn thừa một đoạn là $3$ trượng. Nếu kéo thẳng sợi dây ra sao cho đầu dây chạm đất thì đầu dây cách gốc cây $8$ trượng. Hỏi sợi dây dài bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-bai-toan-1.svg' | relative_url }}" alt="Minh họa Bài toán 1 — sợi dây treo trên đỉnh cây">
  <figcaption>Hình vẽ Bài toán 1 (dây treo trên đỉnh cây)</figcaption>
</figure>

Đáp số trong cuốn sách được viết dưới dạng:
$$\frac{1}{2}\left(\frac{64}{3} + 3\right) = \frac{73}{6} \text{ trượng}.$$

Ta có thể phục hồi lại lời giải như sau. Bài toán có dạng tìm cạnh huyền $c$ của một tam giác vuông biết một cạnh $a$ của góc vuông và hiệu $d$ của cạnh huyền và cạnh góc vuông kia. Ta thấy:
$$c^2 = a^2 + (c - d)^2 \implies 2cd = a^2 + d^2 \implies c = \frac{1}{2}\left(\frac{a^2}{d} + d\right).$$

### Bài toán 2
Có một cây tre dài $10$ trượng. Bỗng nhiên cây tre bị gãy và ngọn cây tre chạm đất ở một chỗ xa gốc cây tre $3$ trượng. Hỏi chỗ gãy của cây tre cao bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-07-pitago-bai-toan-2.svg' | relative_url }}" alt="Minh họa Bài toán 2 — cây tre bị gãy">
  <figcaption>Hình vẽ Bài toán 2 (cây tre bị gãy)</figcaption>
</figure>

Đáp số của bài toán được viết dưới dạng:
$$\frac{1}{2}\left(10 - \frac{9}{10}\right) = \frac{91}{20} \text{ trượng}$$
*(bản in gốc ghi $\frac{92}{20}$ trượng)*.

Bài toán này có dạng tìm một cạnh $a$ của góc vuông của một tam giác vuông biết tổng $d$ của cạnh này với cạnh huyền và cạnh góc vuông kia là $b$. Ta thấy:
$$(d - a)^2 = a^2 + b^2 \implies 2da = d^2 - b^2 \implies a = \frac{1}{2}\left(d - \frac{b^2}{d}\right).$$

Ở Ấn Độ bài toán này xuất hiện trong một cuốn sách ở thế kỉ 9 (sau công nguyên) và sau đó ở châu Âu. Như vậy, bài toán cổ này của Trung Quốc đã được truyền bá qua Ấn Độ rồi sang châu Âu.

Sự phát hiện ra *"định lí về cạnh của góc vuông"* đã đưa người Trung Quốc cổ đại đến những phát hiện quan trọng khác về tính tỉ lệ cạnh các tam giác đồng dạng, về phép lấy căn bậc hai và ba, về lời giải nhiều loại phương trình bậc hai, v.v... Thời kì đó họ đã đi xa hơn các nền văn minh khác trong toán học, đặc biệt là trong hình học. Tuy nhiên, cách học phụ thuộc quá nhiều vào việc trích dẫn các tác giả cổ điển đã kìm hãm sự sáng tạo toán học ở các thế hệ sau này ở Trung Quốc (và cả ở Việt Nam ta).
