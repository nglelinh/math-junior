---
layout: thtt_article
title: "Xác suất có điều kiện (kỳ 2)"
slug: "04-xac-suat-co-dieu-kien-ky-2"
section: "Diễn đàn dạy học toán"
author: "Trần Quang Thuận (GV Vinschool Ocean Park, Hà Nội) – Hà Văn Thắng (GV THPT Ngô Sĩ Liên, Bắc Giang)"
issue: 576
month: 6
year: 2025
magazine_pages: "14–17"
lang: vi
permalink: /thtt/576/04-xac-suat-co-dieu-kien-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán theo chương trình và SGK mới">
</figure>

### Dạng 5. Sử dụng công thức Bayes

**Công thức Bayes.** Xác suất của biến cố $A$, với điều kiện $B$ đã xảy ra là:
$$P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B \mid A) \cdot P(A) + P(B \mid \overline{A}) \cdot P(\overline{A})}.$$
Như vậy để tính được $P(A \mid B)$ ta cần tính đủ bộ $4$ xác suất, gồm: $P(A),\; P(\overline{A}),\; P(B \mid A)$ và $P(B \mid \overline{A})$.

**Thí dụ 1.** *Năm 2001, Cộng đồng châu Âu có làm một đợt kiểm tra rộng rãi các con bò để phát hiện những con bị bệnh bò điên. Không có xét nghiệm nào cho kết quả chính xác $100\%$. Một loại xét nghiệm, mà ở đây ta gọi là xét nghiệm $X$ có kết quả như sau: **Độ nhạy (Sensitivity)** của xét nghiệm là xác suất chọn được một mẫu dương tính biết rằng mẫu bị nhiễm bệnh, xét nghiệm $X$ có độ nhạy là $84\%$; **Dương tính giả (False Positive)** là kết quả sai lệch khi mà xét nghiệm dương tính nhưng thực tế không bị nhiễm bệnh, xét nghiệm $X$ có xác suất dương tính giả là $8\%$. Biết rằng tỉ lệ bò bị mắc bệnh bò điên ở Hà Lan là $13$ con trên $1\,000\,000$ con. Chọn ngẫu nhiên một con bò để xét nghiệm. Tính xác suất để con bò bị bệnh biết rằng con bò được xét nghiệm dương tính.*

*(Nguồn: F. M. Dekking et al., A modern introduction to probability and statistics — Understanding why and how, Springer, 2005).*

**Lời giải.** Xét hai biến cố:
- $B$: "Con bò được chọn ra bị mắc bệnh bò điên".
- $T^+$: "Con bò được chọn ra có phản ứng dương tính".

Từ giả thiết:
- Xác suất chọn được con bò phản ứng dương tính, biết rằng con bò bị bệnh là $84\%$ suy ra $P(T^+ \mid B) = 84\%$.
- Xác suất chọn được con bò phản ứng dương tính, biết con bò không bị bệnh là $8\%$ suy ra $P(T^+ \mid \overline{B}) = 8\%$.
- Tỉ lệ bò bị mắc bệnh bò điên ở Hà Lan là $13$ con trên $1\,000\,000$ con suy ra $P(B) = 0{,}000013$. Sử dụng công thức biến cố đối ta được $P(\overline{B}) = 1 - 0{,}000013 = 0{,}999987$.
- Sử dụng công thức Bayes ta có:
$$P(B \mid T^+) = \frac{P(B) \cdot P(T^+ \mid B)}{P(B) \cdot P(T^+ \mid B) + P(\overline{B}) \cdot P(T^+ \mid \overline{B})} = \frac{13 \cdot 10^{-6} \cdot 84 \cdot 10^{-2}}{13 \cdot 10^{-6} \cdot 84 \cdot 10^{-2} + 0{,}999987 \cdot 8 \cdot 10^{-2}} \approx 0{,}000136.$$

Vậy khi một con bò ở Hà Lan có phản ứng dương tính với xét nghiệm $X$ thì xác suất để nó bị mắc bệnh bò điên là khoảng $0{,}000136$.

**Thí dụ 2.** *Có $10$ sinh viên thi môn Tiếng Anh. Biết đề thi gồm $20$ câu hỏi và kết quả thu được chia làm $3$ nhóm: Nhóm I gồm $2$ sinh viên (trả lời đúng được $20$ câu hỏi); Nhóm II gồm $3$ sinh viên (trả lời đúng được $16$ câu hỏi); Nhóm III gồm $5$ sinh viên (trả lời đúng được $10$ câu hỏi). Gọi ngẫu nhiên một sinh viên và đưa cho sinh viên này gói $4$ câu hỏi (trong số $20$ câu hỏi đã làm), tính xác suất để chọn được sinh viên thuộc Nhóm II biết rằng sinh viên này trả lời đúng được gói $4$ câu hỏi.*

**Lời giải.** Gọi $A_1, A_2, A_3$ lần lượt là các biến cố chọn một sinh viên thuộc Nhóm I, Nhóm II, Nhóm III. Nên $A_1, A_2, A_3$ là hệ biến cố đầy đủ.

Gọi $B$: "Sinh viên trả lời được gói $4$ câu hỏi".

Ta có:
$$P(A_1) = \frac{C_2^1}{C_{10}^1} = \frac{1}{5}; \qquad P(A_2) = \frac{C_3^1}{C_{10}^1} = \frac{3}{10}; \qquad P(A_3) = \frac{C_5^1}{C_{10}^1} = \frac{1}{2}.$$
Ta có:
$$P(B \mid A_1) = \frac{C_{20}^4}{C_{20}^4} = 1; \qquad P(B \mid A_2) = \frac{C_{16}^4}{C_{20}^4} = \frac{364}{969}; \qquad P(B \mid A_3) = \frac{C_{10}^4}{C_{20}^4} = \frac{14}{323}.$$
Áp dụng công thức xác suất toàn phần ta có:
$$P(B) = P(B \mid A_1) \cdot P(A_1) + P(B \mid A_2) \cdot P(A_2) + P(B \mid A_3) \cdot P(A_3) = 1 \cdot \frac{1}{5} + \frac{364}{969} \cdot \frac{3}{10} + \frac{14}{323} \cdot \frac{1}{2} = \frac{108}{323}.$$
Xác suất để chọn được sinh viên thuộc Nhóm II biết rằng sinh viên trả lời được cả $4$ câu hỏi là $P(A_2 \mid B)$. Áp dụng công thức Bayes, ta có:
$$P(A_2 \mid B) = \frac{P(B \mid A_2) \cdot P(A_2)}{P(B)} = \frac{\dfrac{364}{969} \cdot \dfrac{3}{10}}{\dfrac{108}{323}} = \frac{91}{270} \approx 0{,}337.$$

### III. BÀI TẬP TỰ LUYỆN

**Bài 1.** Tại một nhà máy sản xuất linh kiện điện tử tỉ lệ sản phẩm đạt tiêu chuẩn là $80\%$. Trước khi xuất xưởng ra thị trường, các linh kiện điện tử đều phải qua khâu kiểm tra chất lượng để đóng dấu OTK. Vì sự kiểm tra không tuyệt đối hoàn hảo nên: Nếu một linh kiện điện tử đạt tiêu chuẩn thì nó có xác suất $0{,}99$ được đóng dấu OTK; Nếu một linh kiện điện tử không đạt tiêu chuẩn thì nó có xác suất $0{,}95$ không được đóng dấu OTK. Chọn ngẫu nhiên một linh kiện điện tử của nhà máy này trên thị trường. Tính xác suất để linh kiện điện tử được chọn không được đóng dấu OTK.

**Bài 2.** Có $5\%$ dân số mắc bệnh $X$. Có một xét nghiệm để phát hiện bệnh $X$. Đối với người mắc bệnh $X$, xác suất xét nghiệm này không dương tính là $2\%$. Đối với người không mắc bệnh $X$, xác suất xét nghiệm này dương tính là $3\%$. Chọn ngẫu nhiên một người và tiến hành xét nghiệm. Tính xác suất các biến cố:
- $W$: "người đó không bị bệnh $X$ và kết quả xét nghiệm dương tính";
- $Y$: "người đó bị bệnh $X$ và kết quả xét nghiệm không dương tính".

**Bài 3.** Theo một số liệu thống kê, năm 2004 ở Canada có $65\%$ nam giới là thừa cân và $53{,}4\%$ nữ giới là thừa cân. Nam giới và nữ giới ở Canada đều chiếm $50\%$ dân số cả nước. Hỏi rằng, trong năm 2004, xác suất để một người Canada được chọn ngẫu nhiên là người thừa cân bằng bao nhiêu?

**Bài 4.** Một hộp có $60$ viên bi màu xanh và $40$ viên bi màu đỏ; các viên bi có kích thước và khối lượng như nhau. Sau khi thống kê, người ta thấy: có $50\%$ số viên bi màu xanh có dán nhãn và $75\%$ số viên bi màu đỏ có dán nhãn; những viên bi còn lại không dán nhãn. Lấy ra ngẫu nhiên một viên bi trong hộp. Sử dụng công thức xác suất toàn phần, tính xác suất để viên bi được lấy ra có dán nhãn.

**Câu 5.** Giả sử có một loại bệnh mà tỉ lệ người mắc bệnh là $0{,}1\%$. Giả sử có một loại xét nghiệm, mà ai mắc bệnh khi xét nghiệm cũng có phản ứng dương tính, nhưng tỉ lệ phản ứng dương tính giả là $5\%$ (tức là trong số những người không bị bệnh có $5\%$ số người xét nghiệm lại có phản ứng dương tính). Khi một người xét nghiệm có phản ứng dương tính thì khả năng mắc bệnh của người đó là bao nhiêu phần trăm (làm tròn kết quả đến hàng phần trăm)?

**Câu 6.** Có hai chiếc hộp, hộp I có $5$ viên bi màu trắng và $5$ viên bi màu đen, hộp II có $6$ viên bi màu trắng và $4$ viên bi màu đen, các viên bi có cùng kích thước và khối lượng. Lấy ngẫu nhiên một viên bi từ hộp I bỏ sang hộp II. Sau đó lấy ngẫu nhiên một viên bi từ hộp II.
- a) Tính xác suất để viên bi được lấy ra từ hộp II là viên bi màu trắng.
- b) Giả sử viên bi được lấy ra từ hộp II là viên bi màu trắng. Tính xác suất viên bi màu trắng đó thuộc hộp I.

**Câu 7.** Một loại linh kiện do hai nhà máy số I, số II cùng sản xuất. Tỉ lệ phế phẩm của các nhà máy I, II lần lượt là $4\%;\; 3\%$. Trong một lô linh kiện để lẫn lộn $80$ sản phẩm của nhà máy số I và $120$ sản phẩm của nhà máy số II. Một khách hàng lấy ngẫu nhiên một linh kiện từ lô hàng đó.
- a) Tính xác suất để linh kiện được lấy ra là linh kiện tốt.
- b) Giả sử linh kiện được lấy ra là linh kiện phế phẩm. Xác suất linh kiện đó do nhà máy nào sản xuất là cao hơn?

**Câu 8.** Một chiếc hộp có $80$ viên bi, trong đó có $50$ viên bi màu đỏ và $30$ viên bi màu vàng; các viên bi có kích thước và khối lượng như nhau. Sau khi kiểm tra, người ta thấy có $60\%$ số viên bi màu đỏ đánh số và $50\%$ số viên bi màu vàng có đánh số, những viên bi còn lại không đánh số. Các mệnh đề sau đúng hay sai?
- a) Số viên bi màu đỏ có đánh số là $30$.
- b) Số viên bi màu vàng không đánh số là $15$.
- c) Lấy ra ngẫu nhiên một viên bi trong hộp. Xác suất để viên bi được lấy ra có đánh số là $\dfrac{3}{5}$.
- d) Lấy ra ngẫu nhiên một viên bi trong hộp. Xác suất để viên bi được lấy ra không có đánh số là $\dfrac{7}{16}$.

**Câu 11.** Giả sử tỉ lệ người dân của tỉnh Khánh Hòa nghiện thuốc lá là $20\%$; tỉ lệ người bị bệnh phổi trong số người nghiện thuốc lá là $70\%$, trong số người không nghiện thuốc lá là $15\%$. Các mệnh đề sau đúng hay sai?
- a) Xác suất người không nghiện thuốc lá của tỉnh Khánh Hòa là $0{,}8$.
- b) Xác suất mà một người dân của tỉnh Khánh Hòa bị bệnh phổi trong trường hợp không nghiện thuốc là $0{,}15$.
- c) Khi ta gặp ngẫu nhiên một người dân của tỉnh Khánh Hòa thì khả năng mà người đó bị bệnh phổi là $31\%$.
- d) Xác suất một người tỉnh Khánh Hòa là người nghiện thuốc lá trong trường hợp bị bệnh phổi là $\dfrac{6}{13}$.

**Câu 12.** Một phân xưởng có $3$ máy cùng sản xuất một loại sản phẩm. Sản lượng của các máy sản xuất ra chiếm tỉ lệ $35\%,\; 40\%,\; 25\%$ toàn bộ sản lượng của phân xưởng. Tỉ lệ phế phẩm của các máy này tương ứng là $1\%,\; 1{,}5\%,\; 0{,}8\%$. Lấy ngẫu nhiên một sản phẩm của phân xưởng để kiểm tra. Các mệnh đề sau đúng hay sai?
- a) Gọi $A$ là biến cố: "Lấy được phế phẩm" khi đó $P(A) = 0{,}0115$.
- b) Xác suất lấy được phế phẩm của máy 1 là $0{,}43$.
- c) Xác suất lấy được phế phẩm của máy 2 là $\dfrac{12}{23}$.
- d) Giả sử sản phẩm lấy ra là phế phẩm, nhiều khả năng sản phẩm đó do máy 3 sản xuất.

**Câu 13.** Cho hai biến cố $A, B$ sao cho $P(A) = 0{,}3;\; P(B) = 0{,}5;\; P(A \mid B) = 0{,}4$. Các mệnh đề sau đúng hay sai?
- a) $P(\overline{A}) = 0{,}7$.
- b) $P(AB) = 0{,}2$.
- c) $P(B \mid A) = 0{,}06$.
- d) $P(B \mid \overline{A}) = \dfrac{241}{350}$.

**Câu 14.** Giả sử tỉ lệ người dân của một tỉnh nghiện thuốc lá là $20\%$; tỉ lệ người bị bệnh phổi trong số người nghiện thuốc lá là $70\%$, trong số người không nghiện thuốc lá là $15\%$. Hỏi khi ta gặp ngẫu nhiên một người dân của tỉnh đó thì khả năng người đó bị bệnh phổi là bao nhiêu? *(kết quả làm tròn đến hàng phần trăm)*

**Câu 15.** Trong một kì thi tốt nghiệp trung học phổ thông, một tỉnh $X$ có $80\%$ học sinh lựa chọn tổ hợp A00 (gồm các môn Toán, Vật lí, Hóa học). Biết rằng, nếu một học sinh chọn tổ hợp A00 thì xác suất để học sinh đó đỗ đại học là $0{,}6$; còn nếu một học sinh không chọn tổ hợp A00 thì xác suất để học sinh đó đỗ đại học là $0{,}7$. Chọn ngẫu nhiên một học sinh của tỉnh $X$ đã tốt nghiệp trung học phổ thông trong kì thi trên. Biết rằng học sinh này đã đỗ đại học. Tính xác suất để học sinh đó chọn tổ hợp A00. *(Kết quả làm tròn đến chữ số thập phân thứ 2)*

**Câu 16.** Có hai chuồng thỏ. Chuồng I có $5$ con thỏ đen và $10$ con thỏ trắng. Chuồng II có $7$ con thỏ đen và $3$ con thỏ trắng. Trước tiên, từ chuồng II lấy ra ngẫu nhiên $1$ con thỏ rồi cho vào chuồng I. Sau đó, từ chuồng I lấy ra ngẫu nhiên $1$ con thỏ. Tính xác suất để con thỏ được lấy ra là con thỏ trắng. *(Kết quả làm tròn đến chữ số thập phân thứ 2)*

**Câu 17.** Trong quân sự, một máy bay chiến đấu của đối phương có thể xuất hiện ở vị trí $X$ với xác suất $0{,}55$. Nếu máy bay đó không xuất hiện ở vị trí $X$ thì nó xuất hiện ở vị trí $Y$. Để phòng thủ, các bệ phóng tên lửa được bố trí tại các vị trí $X$ và $Y$. Khi máy bay đối phương xuất hiện ở vị trí $X$ hoặc $Y$ thì tên lửa sẽ được phóng để hạ máy bay đó. Xét phương án tác chiến sau: *Nếu máy bay xuất hiện tại $X$ thì bắn $2$ quả tên lửa và nếu máy bay xuất hiện tại $Y$ thì bắn $1$ quả tên lửa.* Biết rằng, xác suất bắn trúng máy bay của mỗi quả tên lửa là $0{,}8$ và các bệ phóng tên lửa hoạt động độc lập. Máy bay bị bắn hạ nếu nó trúng ít nhất $1$ quả tên lửa. Tính xác suất bắn hạ máy bay đối phương trong phương án tác chiến nêu trên? *(làm tròn kết quả đến $1$ chữ số thập phân)*
